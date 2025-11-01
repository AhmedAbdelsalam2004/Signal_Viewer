import os
import base64
import tempfile
import shutil
from dash import Dash, dcc, html, Input, Output, State, callback_context, no_update

from data_loader import DataLoader
from channel_manager import ChannelManager
from ai_model_manager import AIModelManager
from visualization_engine import VisualizationEngine
from aliasing_analyzer import AliasingAnalyzer
from app_state import AppStateManager


class StyleManager:
    """Centralized style management for Material Design theme"""

    COLORS = {
        'primary': '#6200EA',
        'secondary': '#00BFA5',
        'success': '#00C853',
        'warning': '#FFB300',
        'danger': '#D32F2F',
        'info': '#0091EA',
        'light': '#FAFAFA',
        'text_primary': '#424242',
        'text_secondary': '#757575',
        'border': '#E0E0E0',
        'background': '#F5F5F5',
        'card_bg': '#FFFFFF'
    }

    @staticmethod
    def card(extra_style=None):
        base = {
            'backgroundColor': StyleManager.COLORS['card_bg'],
            'borderRadius': '12px',
            'padding': '24px',
            'boxShadow': '0 2px 8px rgba(0,0,0,0.08)',
            'border': f"1px solid {StyleManager.COLORS['border']}"
        }
        return {**base, **(extra_style or {})}

    @staticmethod
    def button(color='primary', extra_style=None):
        base = {
            'backgroundColor': StyleManager.COLORS[color],
            'color': 'white',
            'border': 'none',
            'padding': '12px 24px',
            'borderRadius': '4px',
            'fontSize': '14px',
            'fontWeight': '500',
            'cursor': 'pointer',
            'width': '100%',
            'transition': 'all 0.2s ease',
            'letterSpacing': '0.25px',
            'boxShadow': '0 1px 3px rgba(0,0,0,0.12)',
            'textTransform': 'none'
        }
        return {**base, **(extra_style or {})}

    @staticmethod
    def label():
        return {
            'color': StyleManager.COLORS['text_secondary'],
            'fontSize': '12px',
            'fontWeight': '600',
            'textTransform': 'uppercase',
            'letterSpacing': '0.5px',
            'marginBottom': '8px',
            'display': 'block'
        }

    @staticmethod
    def section_header():
        return {
            'color': StyleManager.COLORS['text_primary'],
            'fontSize': '16px',
            'fontWeight': '700',
            'marginBottom': '16px',
            'textTransform': 'uppercase',
            'letterSpacing': '0.5px'
        }

    @staticmethod
    def upload_box():
        return {
            'width': '100%',
            'height': '140px',
            'lineHeight': '140px',
            'borderWidth': '2px',
            'borderStyle': 'dashed',
            'borderRadius': '12px',
            'borderColor': StyleManager.COLORS['primary'],
            'textAlign': 'center',
            'backgroundColor': StyleManager.COLORS['light'],
            'cursor': 'pointer',
            'transition': 'all 0.3s ease',
            'marginTop': '12px'
        }


class ComponentBuilder:
    """Reusable component builder for consistent UI elements"""

    @staticmethod
    def create_card(title, children, extra_style=None):
        return html.Div(style=StyleManager.card(extra_style), children=[
            html.H2(title, style=StyleManager.section_header()),
            *children
        ])

    @staticmethod
    def create_label(text):
        return html.Label(text, style=StyleManager.label())

    @staticmethod
    def create_button(text, id_val, color='primary', n_clicks=0, extra_style=None):
        return html.Button(text, id=id_val, n_clicks=n_clicks,
                           style=StyleManager.button(color, extra_style))

    @staticmethod
    def create_stat_card(value, label, icon_color, percentage=None):
        return html.Div(style={
            **StyleManager.card(),
            'display': 'flex',
            'alignItems': 'center',
            'gap': '16px',
            'minHeight': '100px'
        }, children=[
            html.Div(style={
                'width': '60px',
                'height': '60px',
                'borderRadius': '12px',
                'backgroundColor': f"{icon_color}20",
                'display': 'flex',
                'alignItems': 'center',
                'justifyContent': 'center',
                'fontSize': '24px',
                'color': icon_color
            }, children='📊'),
            html.Div(style={'flex': 1}, children=[
                html.Div(value, style={
                    'fontSize': '28px',
                    'fontWeight': '700',
                    'color': StyleManager.COLORS['text_primary']
                }),
                html.Div(label, style={
                    'fontSize': '12px',
                    'color': StyleManager.COLORS['text_secondary'],
                    'textTransform': 'uppercase',
                    'marginTop': '4px'
                }),
                html.Div(percentage or '', style={
                    'fontSize': '11px',
                    'color': StyleManager.COLORS['success'],
                    'marginTop': '4px'
                })
            ])
        ])

    @staticmethod
    def create_radio_group(id_val, options, value, label_text=None):
        components = []
        if label_text:
            components.append(ComponentBuilder.create_label(label_text))
        components.append(
            dcc.RadioItems(
                id=id_val,
                options=options,
                value=value,
                labelStyle={'display': 'inline-block', 'marginRight': '20px'},
                style={'marginTop': '8px'},
                inputStyle={'marginRight': '8px'}
            )
        )
        return html.Div(components)

    @staticmethod
    def create_slider_section(id_val, label_text, min_val, max_val, value, output_id):
        return html.Div([
            ComponentBuilder.create_label(label_text),
            html.Div(id=output_id, style={
                'textAlign': 'center',
                'fontWeight': '700',
                'fontSize': '20px',
                'color': StyleManager.COLORS['primary'],
                'marginBottom': '12px',
                'marginTop': '12px'
            }),
            dcc.Slider(
                id=id_val,
                min=min_val,
                max=max_val,
                step=1,
                value=value,
                marks=None,
                tooltip={"placement": "bottom", "always_visible": False}
            )
        ])


class MedicalSignalApp:
    def __init__(self):
        self.app = Dash(__name__, prevent_initial_callbacks="initial_duplicate")
        self.server = self.app.server

        # Initialize components
        self.data_loader = DataLoader()
        self.channel_manager = ChannelManager()
        self.ai_manager = AIModelManager()
        self.visualization_engine = VisualizationEngine()
        self.aliasing_analyzer = AliasingAnalyzer()
        self.state_manager = AppStateManager()
        self.temp_data_dir = None

        self.setup_layout()
        self.setup_callbacks()

    def setup_layout(self):
        self.app.layout = html.Div(style={
            'backgroundColor': StyleManager.COLORS['background'],
            'minHeight': '100vh',
            'fontFamily': 'Roboto, -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif',
            'padding': '24px'
        }, children=[
            # Simple Header
            html.Div(style={
                'marginBottom': '32px'
            }, children=[
                html.H1("BioSignal Monitor", style={
                    'color': StyleManager.COLORS['primary'],
                    'fontSize': '32px',
                    'fontWeight': '700',
                    'margin': 0,
                    'letterSpacing': '0.5px'
                })
            ]),

            # Main Content Container
            html.Div(children=[
                # Main Layout Grid
                html.Div(style={
                    'display': 'grid',
                    'gridTemplateColumns': '380px 1fr',
                    'gap': '24px',
                    'alignItems': 'start'
                }, children=[
                    # Left Sidebar - Sticky Position
                    html.Div(style={
                        'display': 'flex',
                        'flexDirection': 'column',
                        'gap': '24px',
                        'position': 'sticky',
                        'top': '24px',
                        'maxHeight': 'calc(100vh - 120px)',
                        'overflowY': 'auto',
                        'paddingRight': '8px'
                    }, children=[
                        # Data Source Card
                        ComponentBuilder.create_card("Data Source", [
                            ComponentBuilder.create_radio_group(
                                "dataset-type",
                                [{"label": "ECG", "value": "ECG"}, {"label": "EEG", "value": "EEG"}],
                                "ECG",
                                "Signal Type"
                            ),
                            html.Div(style={'marginTop': '16px'}),
                            ComponentBuilder.create_label("Upload Data Files"),
                            html.P("Drag and drop files or click to browse", style={
                                'fontSize': '11px',
                                'color': StyleManager.COLORS['text_secondary'],
                                'marginTop': '4px',
                                'marginBottom': '8px'
                            }),
                            dcc.Upload(
                                id='upload-data',
                                children=html.Div([
                                    html.Div('☁️', style={'fontSize': '40px', 'marginBottom': '8px'}),
                                    html.Div('Drag & Drop or ', style={'display': 'inline',
                                                                       'color': StyleManager.COLORS['text_secondary']}),
                                    html.A('Select Files',
                                           style={'color': StyleManager.COLORS['primary'], 'fontWeight': '600'})
                                ], style={'lineHeight': 'normal', 'paddingTop': '30px'}),
                                style=StyleManager.upload_box(),
                                multiple=True,
                                accept='.dat,.hea,.atr,.edf,.rec'
                            ),
                            html.Div(style={'marginTop': '16px'}),
                            ComponentBuilder.create_button("Load Data", "load-btn", 'success'),
                            html.Div(id="load-output", style={
                                'marginTop': '12px',
                                'fontSize': '12px',
                                'minHeight': '40px'
                            })
                        ]),

                        # Display Options Card
                        ComponentBuilder.create_card("Display Options", [
                            ComponentBuilder.create_label("Select Patients"),
                            dcc.Dropdown(id="patients-dropdown", multi=True,
                                         placeholder="Select one or more patients",
                                         style={'marginBottom': '16px'}),
                            ComponentBuilder.create_label("Select Channels"),
                            dcc.Dropdown(id="channels-dropdown", multi=True,
                                         placeholder="Auto-selects first 3 if empty",
                                         style={'marginBottom': '12px'}),
                            ComponentBuilder.create_button("Select All Channels", "select-all-channels-btn",
                                                           'secondary', extra_style={'fontSize': '12px'}),
                            html.Div(style={'marginTop': '16px'}),
                            ComponentBuilder.create_radio_group(
                                "domain-switch",
                                [{'label': 'Time Domain', 'value': 'time'},
                                 {'label': 'Frequency Domain', 'value': 'frequency'}],
                                'time',
                                "Analysis Domain"
                            ),
                            html.Div(style={'marginTop': '16px'}),
                            ComponentBuilder.create_label("Visualization Type"),
                            dcc.Dropdown(id="viz-type", value="icu", style={'marginBottom': '16px'}),
                            ComponentBuilder.create_radio_group(
                                "overlay-mode",
                                [{"label": "Overlay", "value": "overlay"},
                                 {"label": "Separate", "value": "separate"}],
                                "overlay",
                                "Channel Display Mode"
                            ),
                            html.Div(id="channel-info", style={
                                'marginTop': '12px',
                                'fontSize': '12px',
                                'color': StyleManager.COLORS['text_secondary']
                            })
                        ]),

                        # Playback Controls Card
                        ComponentBuilder.create_card("Playback Controls", [
                            ComponentBuilder.create_label("Speed"),
                            dcc.Slider(id="speed", min=0.1, max=10, step=0.1, value=1,
                                       marks={0.5: "0.5x", 1: "1x", 2: "2x", 5: "5x", 10: "10x"}),
                            html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr',
                                            'gap': '12px', 'marginTop': '16px'}, children=[
                                html.Div([
                                    ComponentBuilder.create_label("Update (ms)"),
                                    dcc.Input(id="chunk-ms", type="number", value=200, min=20, step=10,
                                              style={'width': '100%', 'padding': '8px', 'borderRadius': '6px',
                                                     'border': f"1px solid {StyleManager.COLORS['border']}"})
                                ]),
                                html.Div([
                                    ComponentBuilder.create_label("Window (s)"),
                                    dcc.Input(id="display-window", type="number", value=8, min=1, step=1,
                                              style={'width': '100%', 'padding': '8px', 'borderRadius': '6px',
                                                     'border': f"1px solid {StyleManager.COLORS['border']}"})
                                ])
                            ]),
                            html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr 1fr',
                                            'gap': '12px', 'marginTop': '16px'}, children=[
                                ComponentBuilder.create_button("Play", "play-btn", 'success'),
                                ComponentBuilder.create_button("Pause", "pause-btn", 'warning'),
                                ComponentBuilder.create_button("Reset", "reset-btn", 'danger')
                            ])
                        ]),

                        # Time Domain Analysis Card
                        html.Div(id='time-analysis-card', children=[
                            ComponentBuilder.create_card("Time Domain Analysis", [
                                ComponentBuilder.create_slider_section(
                                    "sampling-freq-slider",
                                    "Set Target Sampling Rate (Fs)",
                                    10, 500, 100,
                                    "sampling-freq-slider-output"
                                ),
                                html.Div(id='nyquist-info-time', style={'marginTop': '16px'})
                            ])
                        ], style={'display': 'none'}),

                        # Frequency Analysis Card
                        html.Div(id='freq-analysis-card', children=[
                            ComponentBuilder.create_card("Frequency Analysis", [
                                html.Div(id='nyquist-info', style={'marginBottom': '16px'}),
                                ComponentBuilder.create_slider_section(
                                    "resampling-freq-slider",
                                    "Set Target Sampling Rate (Fs) for FFT",
                                    10, 500, 100,
                                    "resampling-freq-slider-output"
                                ),
                                html.Div(id="fft-computation-time", style={'marginTop': '16px'})
                            ])
                        ], style={'display': 'none'}),

                        # AI Analysis Card
                        ComponentBuilder.create_card("AI Analysis", [
                            html.P("Analyze the currently displayed signal window.", style={
                                'fontSize': '14px',
                                'color': StyleManager.COLORS['text_secondary'],
                                'marginBottom': '16px'
                            }),
                            html.Div(style={'display': 'flex', 'flexDirection': 'column', 'gap': '12px'}, children=[
                                ComponentBuilder.create_button("Run 1D AI Analysis", "ai-analyze-btn", 'info'),
                                ComponentBuilder.create_button("Run 2D AI Analysis", "ai-analyze-2d-btn", 'primary')
                            ])
                        ])
                    ]),

                    # Right Content Area
                    html.Div(style={'display': 'flex', 'flexDirection': 'column', 'gap': '24px'}, children=[
                        # Main Graph Card
                        ComponentBuilder.create_card("Signal Visualization", [
                            html.P("Click on any graph to zoom in for detailed view", style={
                                'fontSize': '12px',
                                'color': StyleManager.COLORS['text_secondary'],
                                'marginBottom': '12px',
                                'fontStyle': 'italic'
                            }),
                            dcc.Graph(id="main-graph", config={"displayModeBar": True},
                                      style={'height': '500px'})
                        ], {'padding': '16px'}),

                        # AI Results Card
                        ComponentBuilder.create_card("AI Analysis Results", [
                            html.Div(id="ai-analysis-output", style={
                                'fontSize': '14px',
                                'maxHeight': '300px',
                                'overflowY': 'auto',
                                'paddingRight': '10px'
                            })
                        ])
                    ])
                ])
            ]),

            # Hidden Components
            dcc.Interval(id="interval", interval=200, n_intervals=0),
            dcc.Store(id="app-state", data=None),
            dcc.Store(id="uploaded-files-store", data=None),

            # Modal for zoomed graph view
            html.Div(id='graph-modal', style={'display': 'none'}, children=[
                html.Div(style={
                    'position': 'fixed',
                    'top': 0,
                    'left': 0,
                    'width': '100%',
                    'height': '100%',
                    'backgroundColor': 'rgba(0,0,0,0.5)',
                    'zIndex': 1000,
                    'display': 'flex',
                    'alignItems': 'center',
                    'justifyContent': 'center',
                    'padding': '40px'
                }, children=[
                    html.Div(style={
                        'backgroundColor': StyleManager.COLORS['card_bg'],
                        'borderRadius': '12px',
                        'width': '100%',
                        'maxWidth': '1400px',
                        'maxHeight': '90vh',
                        'display': 'flex',
                        'flexDirection': 'column',
                        'boxShadow': '0 10px 40px rgba(0,0,0,0.3)'
                    }, children=[
                        # Modal Header
                        html.Div(style={
                            'padding': '20px 24px',
                            'borderBottom': f"1px solid {StyleManager.COLORS['border']}",
                            'display': 'flex',
                            'justifyContent': 'space-between',
                            'alignItems': 'center'
                        }, children=[
                            html.H3(id='modal-title', style={
                                'margin': 0,
                                'color': StyleManager.COLORS['text_primary'],
                                'fontSize': '20px',
                                'fontWeight': '600'
                            }),
                            html.Button('✕', id='close-modal-btn', n_clicks=0, style={
                                'backgroundColor': 'transparent',
                                'border': 'none',
                                'fontSize': '28px',
                                'cursor': 'pointer',
                                'color': StyleManager.COLORS['text_secondary'],
                                'padding': '0',
                                'width': '32px',
                                'height': '32px',
                                'lineHeight': '32px'
                            })
                        ]),
                        # Modal Content
                        html.Div(style={
                            'padding': '24px',
                            'flex': 1,
                            'overflowY': 'auto'
                        }, children=[
                            dcc.Graph(id="zoomed-graph", config={"displayModeBar": True},
                                      style={'height': '70vh'})
                        ])
                    ])
                ])
            ])
        ])

    def setup_callbacks(self):
        # File Upload Handler
        @self.app.callback(
            [Output("uploaded-files-store", "data"),
             Output("load-output", "children", allow_duplicate=True)],
            Input("upload-data", "contents"),
            State("upload-data", "filename"),
            prevent_initial_call=True
        )
        def handle_upload(contents_list, filenames_list):
            if not contents_list or not filenames_list:
                return None, "No files uploaded"

            try:
                if self.temp_data_dir and os.path.exists(self.temp_data_dir):
                    shutil.rmtree(self.temp_data_dir)

                self.temp_data_dir = tempfile.mkdtemp(prefix="biosignal_upload_")

                file_count = 0
                for content, filename in zip(contents_list, filenames_list):
                    if content is None:
                        continue

                    content_type, content_string = content.split(',')
                    decoded = base64.b64decode(content_string)

                    file_path = os.path.join(self.temp_data_dir, filename)
                    with open(file_path, 'wb') as f:
                        f.write(decoded)
                    file_count += 1

                if file_count == 0:
                    return None, "No valid files uploaded"

                uploaded_info = {
                    'directory': self.temp_data_dir,
                    'file_count': file_count,
                    'filenames': filenames_list
                }

                message = html.Div([
                    html.Div(f"✓ Uploaded {file_count} file(s)",
                             style={'color': StyleManager.COLORS['success'], 'fontWeight': '600'}),
                    html.Div(f"Files: {', '.join(filenames_list[:5])}" +
                             (f" and {len(filenames_list) - 5} more..." if len(filenames_list) > 5 else ""),
                             style={'fontSize': '11px', 'marginTop': '4px',
                                    'color': StyleManager.COLORS['text_secondary']})
                ])

                return uploaded_info, message

            except Exception as e:
                return None, html.Div(f"Upload error: {str(e)}",
                                      style={'color': StyleManager.COLORS['danger']})

        # Slider Output Updates
        @self.app.callback(
            Output("sampling-freq-slider-output", "children", allow_duplicate=True),
            Input("sampling-freq-slider", "value"),
            prevent_initial_call=True
        )
        def update_slider_output_display(value):
            return f"{value} Hz" if value is not None else no_update

        @self.app.callback(
            Output("resampling-freq-slider-output", "children", allow_duplicate=True),
            Input("resampling-freq-slider", "value"),
            prevent_initial_call=True
        )
        def update_resampling_slider_output_display(value):
            return f"{value} Hz" if value is not None else no_update

        # Update Sliders Based on Patient Selection
        @self.app.callback(
            [Output("sampling-freq-slider", "max"),
             Output("sampling-freq-slider", "value"),
             Output("sampling-freq-slider", "marks"),
             Output("sampling-freq-slider-output", "children", allow_duplicate=True),
             Output("resampling-freq-slider", "max"),
             Output("resampling-freq-slider", "value"),
             Output("resampling-freq-slider", "marks"),
             Output("resampling-freq-slider-output", "children", allow_duplicate=True)],
            Input("patients-dropdown", "value"),
            prevent_initial_call=True
        )
        def update_sampling_slider(selected_patients):
            patients = self.state_manager.global_data.get("patients", [])
            slider_max = 500

            if not selected_patients or not patients:
                slider_val = 100
                default_marks = {10: '10Hz', 100: '100Hz', 250: '250Hz', slider_max: f'{slider_max}'}
                slider_text = f"{slider_val}"
                return (slider_max, slider_val, default_marks, slider_text,
                        slider_max, slider_val, default_marks, slider_text)

            try:
                pid = int(selected_patients[0])
                if pid >= len(patients):
                    return (no_update,) * 8

                patient = patients[pid]
                fs = float(patient.get("header", {}).get("sampling_frequency", 250.0))
                fs_int = int(fs)
                slider_val = fs_int

                marks = {10: '10', slider_max: f'{slider_max}'}
                nyquist_val = int(fs_int / 2)
                if 10 < nyquist_val < slider_max:
                    marks[nyquist_val] = f'{nyquist_val}'
                if 10 < fs_int < slider_max:
                    marks[fs_int] = f'{fs_int}'
                over_sample_val = int(fs_int * 1.5)
                if 10 < over_sample_val < slider_max:
                    marks[over_sample_val] = f'{over_sample_val}'

                slider_text = f"{slider_val}"
                return (slider_max, slider_val, marks, slider_text,
                        slider_max, slider_val, marks, slider_text)

            except (ValueError, IndexError, TypeError):
                return (no_update,) * 8

        # Update Visualization Options
        @self.app.callback(
            Output("viz-type", "options"),
            Input("domain-switch", "value")
        )
        def update_viz_options(domain):
            if domain == 'time':
                return [
                    {"label": "Standard Monitor", "value": "icu"},
                    {"label": "Ping-Pong Overlay", "value": "pingpong"},
                    {"label": "Polar View", "value": "polar"},
                    {"label": "Cross-Recurrence Plot", "value": "crossrec"}
                ]
            else:
                return [
                    {"label": "Frequency Spectrum", "value": "icu"},
                    {"label": "Spectral Comparison", "value": "pingpong"},
                    {"label": "Spectral Polar View", "value": "polar"},
                    {"label": "Spectral Cross-Recurrence", "value": "crossrec"}
                ]

        # Select All Channels
        @self.app.callback(
            Output("channels-dropdown", "value"),
            Input("select-all-channels-btn", "n_clicks"),
            State("patients-dropdown", "value"),
            prevent_initial_call=True
        )
        def select_all_channels(n_clicks, selected_patients):
            if not n_clicks or not selected_patients:
                return no_update

            patients = self.state_manager.global_data.get("patients", [])
            if not patients:
                return no_update

            try:
                pid = int(selected_patients[0])
                if pid >= len(patients):
                    return no_update
            except (ValueError, IndexError):
                return no_update

            patient = patients[pid]
            if "ecg" not in patient or patient["ecg"] is None:
                return no_update

            all_channels = [c for c in patient["ecg"].columns if c.startswith("signal_")]
            return all_channels

        # Load Data
        @self.app.callback(
            [Output("load-output", "children", allow_duplicate=True),
             Output("patients-dropdown", "options"),
             Output("channels-dropdown", "options"),
             Output("channel-info", "children")],
            Input("load-btn", "n_clicks"),
            [State("dataset-type", "value"),
             State("uploaded-files-store", "data")],
            prevent_initial_call=True
        )
        def load_data(nc, dataset_type, uploaded_files):
            if dataset_type == "EEG" and not self.data_loader.PYEDFLIB_AVAILABLE:
                return "pyedflib not installed. Install with: pip install pyedflib", [], [], ""

            if uploaded_files and uploaded_files.get('directory'):
                data_dir = uploaded_files['directory']
            else:
                auto = self.data_loader.find_dataset_directory(dataset_type, ".")
                if auto is None:
                    return f"No {dataset_type} data found. Please upload files first.", [], [], ""
                data_dir = auto

            if not os.path.isdir(data_dir):
                return f"Directory not found: {data_dir}", [], [], ""

            self.state_manager.global_data["dataset_type"] = dataset_type

            if dataset_type == "EEG":
                patients = self.data_loader.load_patient_data(data_dir, dataset_type, max_samples=None,
                                                              max_patients=self.data_loader.MAX_EEG_SUBJECTS)
            else:
                patients = self.data_loader.load_patient_data(data_dir, dataset_type, max_samples=None,
                                                              max_patients=None)

            if not patients:
                return f"No {dataset_type} patients found in {data_dir}.", [], [], ""

            self.state_manager.global_data["patients"] = patients
            self.state_manager.global_data["buffers"] = {}

            for idx, p in enumerate(patients):
                try:
                    fs = float(p["header"].get("sampling_frequency", 250.0)) if p.get("header") else 250.0
                    self.state_manager.ensure_buffers_for_patient(idx, fs, display_window=8)
                except Exception as e:
                    print("Buffer init error", e)

            patient_options = [{"label": f"{p['name']} ({p['type']})", "value": idx} for idx, p in enumerate(patients)]

            channel_options = []
            channel_info = ""
            if patients:
                first_patient = patients[0]
                available_channels = [c for c in first_patient["ecg"].columns if c.startswith("signal_")]
                channel_options = [{"label": ch, "value": ch} for ch in available_channels]
                channel_info = f"{dataset_type}: {len(available_channels)} channel(s) available."

            msg = f"✓ Loaded {len(patients)} {dataset_type} {'subjects' if dataset_type == 'EEG' else 'records'} from uploaded files."
            msg_div = html.Div(msg, style={'color': StyleManager.COLORS['success'], 'fontWeight': '600'})

            return msg_div, patient_options, channel_options, channel_info

        # Adjust Interval
        @self.app.callback(
            Output("interval", "interval"),
            Input("chunk-ms", "value"),
            Input("speed", "value")
        )
        def adjust_interval(chunk_ms, speed):
            try:
                cm = max(20, int(float(chunk_ms)))
            except:
                cm = 200
            return cm

        # Modal Control - Open
        @self.app.callback(
            [Output("graph-modal", "style"),
             Output("zoomed-graph", "figure"),
             Output("modal-title", "children")],
            Input("main-graph", "clickData"),
            [State("main-graph", "figure"),
             State("patients-dropdown", "value"),
             State("channels-dropdown", "value")],
            prevent_initial_call=True
        )
        def open_modal(click_data, main_figure, selected_patients, selected_channels):
            if not click_data or not main_figure:
                return {'display': 'none'}, {}, ""

            # Get clicked trace information
            curve_number = click_data['points'][0].get('curveNumber', 0)

            # Extract the clicked trace from the main figure
            if 'data' in main_figure and len(main_figure['data']) > curve_number:
                clicked_trace = main_figure['data'][curve_number]
                trace_name = clicked_trace.get('name', 'Signal')

                # Create a zoomed figure with just the selected trace
                zoomed_fig = {
                    'data': [clicked_trace],
                    'layout': {
                        **main_figure.get('layout', {}),
                        'height': None,
                        'title': None,
                        'showlegend': True
                    }
                }

                # Get patient name for title
                patients = self.state_manager.global_data.get("patients", [])
                patient_name = "Patient"
                if selected_patients and patients:
                    try:
                        pid = int(selected_patients[0])
                        if pid < len(patients):
                            patient_name = patients[pid].get('name', 'Patient')
                    except:
                        pass

                modal_title = f"Zoomed View: {patient_name} - {trace_name}"

                return {'display': 'flex'}, zoomed_fig, modal_title

            return {'display': 'none'}, {}, ""

        # Modal Control - Close
        @self.app.callback(
            Output("graph-modal", "style", allow_duplicate=True),
            Input("close-modal-btn", "n_clicks"),
            prevent_initial_call=True
        )
        def close_modal(n_clicks):
            if n_clicks:
                return {'display': 'none'}
            return no_update

        # AI Analysis
        @self.app.callback(
            Output("ai-analysis-output", "children"),
            [Input("ai-analyze-btn", "n_clicks"),
             Input("ai-analyze-2d-btn", "n_clicks")],
            [State("patients-dropdown", "value"),
             State("channels-dropdown", "value"),
             State("dataset-type", "value"),
             State("app-state", "data"),
             State("display-window", "value"),
             State("speed", "value")],
            prevent_initial_call=True
        )
        def run_ai_analysis(n_clicks_1d, n_clicks_2d, selected_patients, selected_channels,
                            dataset_type, app_state, display_window, speed_val):
            ctx = callback_context
            if not ctx.triggered:
                return "Click an AI Analysis button to analyze current signals"

            button_id = ctx.triggered[0]['prop_id'].split('.')[0]
            is_2d_analysis = (button_id == "ai-analyze-2d-btn")

            try:
                patients = self.state_manager.global_data.get("patients", [])
                if not patients:
                    return html.Div([
                        html.P("No patients loaded. Please load data first.",
                               style={"color": StyleManager.COLORS['danger']})
                    ])

                selected_idxs = self.state_manager.get_selected_patient_indices(selected_patients, patients)
                signal_type = dataset_type if dataset_type else self.state_manager.global_data.get("dataset_type",
                                                                                                   "ECG")

                if is_2d_analysis:
                    return html.Div([
                        html.H4("2D AI Analysis", style={"color": StyleManager.COLORS['primary']}),
                        html.P("2D image-based analysis would be implemented here.",
                               style={"color": StyleManager.COLORS['text_secondary']})
                    ])
                else:
                    self.ai_manager.switch_signal_type(signal_type)

                    all_results = []
                    for pid in selected_idxs[:3]:
                        if pid >= len(patients):
                            continue

                        patient = patients[pid].copy()
                        patient_name = patient.get("name", f"Patient {pid}")

                        if "ecg" not in patient or patient["ecg"] is None:
                            all_results.append(html.Div([
                                html.H4(f"{patient_name}:", style={"color": StyleManager.COLORS['info']}),
                                html.P("No data available for analysis", style={"color": StyleManager.COLORS['danger']})
                            ]))
                            continue

                        pos = 0
                        if app_state and "pos" in app_state and pid < len(app_state["pos"]):
                            pos = app_state["pos"][pid]

                        if pos <= 0:
                            all_results.append(html.Div([
                                html.H4(f"{patient_name}:", style={"color": StyleManager.COLORS['info']}),
                                html.P("No signal data played yet. Start playback first.",
                                       style={"color": StyleManager.COLORS['danger']})
                            ]))
                            continue

                        signal_data = patient["ecg"].iloc[:pos].copy()
                        analysis_result = self.ai_manager.analyze_patient_data_simple(signal_data, signal_type)

                        if analysis_result.get("success"):
                            predictions = analysis_result.get("predictions", [])

                            patient_elements = []
                            patient_elements.append(
                                html.H4(f"{patient_name} ({signal_type}):",
                                        style={"color": StyleManager.COLORS['info'], "marginBottom": "12px",
                                               "fontWeight": "700"})
                            )

                            for i, pred in enumerate(predictions[:5]):
                                confidence = pred.get("confidence", 0)
                                confidence_pct = f"{confidence * 100:.1f}%"
                                label = pred.get("label", "Unknown")

                                if confidence >= 0.8:
                                    confidence_color = StyleManager.COLORS['success']
                                    icon = "✓"
                                elif confidence >= 0.6:
                                    confidence_color = StyleManager.COLORS['warning']
                                    icon = "○"
                                elif confidence >= 0.4:
                                    confidence_color = "#FF6F00"
                                    icon = "△"
                                else:
                                    confidence_color = StyleManager.COLORS['danger']
                                    icon = "·"

                                patient_elements.append(
                                    html.Div([
                                        html.Span(f"{i + 1}. ", style={"fontWeight": "600",
                                                                       "color": StyleManager.COLORS['text_primary']}),
                                        html.Span(f"{icon} ", style={"marginRight": "8px", "color": confidence_color,
                                                                     "fontWeight": "700"}),
                                        html.Span(f"{label}", style={"color": StyleManager.COLORS['text_primary'],
                                                                     "fontWeight": "600"}),
                                        html.Span(f" ({confidence_pct})",
                                                  style={"color": confidence_color, "marginLeft": "10px",
                                                         "fontWeight": "600"})
                                    ], style={
                                        "margin": "6px 0",
                                        "padding": "12px",
                                        "backgroundColor": StyleManager.COLORS['light'],
                                        "borderRadius": "8px",
                                        "borderLeft": f"4px solid {confidence_color}"
                                    })
                                )

                            all_results.append(
                                html.Div(patient_elements,
                                         style={"marginBottom": "24px",
                                                "borderBottom": f"2px solid {StyleManager.COLORS['border']}",
                                                "paddingBottom": "20px"})
                            )
                        else:
                            all_results.append(html.Div([
                                html.H4(f"{patient_name}:", style={"color": StyleManager.COLORS['info']}),
                                html.P(f"Analysis failed", style={"color": StyleManager.COLORS['danger']})
                            ]))

                    if not all_results:
                        return html.Div([
                            html.P("No analysis results available.", style={"color": StyleManager.COLORS['danger']}),
                            html.P("Ensure patients are loaded and playback has started.",
                                   style={"color": StyleManager.COLORS['text_secondary'], "fontSize": "12px"})
                        ])

                    return html.Div(all_results, style={"lineHeight": "1.6"})

            except Exception as e:
                print(f"[AI Analysis] Unexpected error: {e}")
                import traceback
                traceback.print_exc()
                return html.Div([
                    html.P("Unexpected error in AI analysis.", style={"color": StyleManager.COLORS['danger']}),
                    html.P(f"Error details: {str(e)}",
                           style={"color": StyleManager.COLORS['text_secondary'], "fontSize": "11px"}),
                    html.P("Check the console for more information.",
                           style={"color": StyleManager.COLORS['text_secondary'], "fontSize": "12px"})
                ])

        # Main Visualization Update
        @self.app.callback(
            [Output("main-graph", "figure"),
             Output("app-state", "data"),
             Output("fft-computation-time", "children"),
             Output("nyquist-info", "children"),
             Output("freq-analysis-card", "style"),
             Output("nyquist-info-time", "children"),
             Output("time-analysis-card", "style"),
             Output("sampling-freq-slider-output", "children", allow_duplicate=True)],
            [Input("interval", "n_intervals"),
             Input("play-btn", "n_clicks"),
             Input("pause-btn", "n_clicks"),
             Input("reset-btn", "n_clicks"),
             Input("domain-switch", "value")],
            [State("app-state", "data"),
             State("patients-dropdown", "value"),
             State("channels-dropdown", "value"),
             State("overlay-mode", "value"),
             State("viz-type", "value"),
             State("speed", "value"),
             State("chunk-ms", "value"),
             State("display-window", "value"),
             State("resampling-freq-slider", "value"),
             State("sampling-freq-slider", "value")],
            prevent_initial_call=False
        )
        def combined_update(n_intervals, n_play, n_pause, n_reset, domain, state,
                            selected, selected_channels, overlay_mode, viz_type,
                            speed, chunk_ms, display_window,
                            resampling_freq_slider, sampling_freq_time):
            try:
                patients = self.state_manager.global_data.get("patients", [])
                if not patients:
                    empty_fig = self.visualization_engine.create_empty_figure("No patients loaded")
                    return empty_fig, {"playing": False, "pos": [], "write_idx": []}, "", "", {'display': 'none'}, "", {
                        'display': 'none'}, no_update

                state = self.state_manager.initialize_state(patients)

                ctx = callback_context
                trigger = getattr(ctx, "triggered_id", None)
                if trigger is None and ctx.triggered:
                    trigger = ctx.triggered[0]["prop_id"].split(".")[0]

                state = self.state_manager.update_playback_state(patients, trigger, state,
                                                                 float(chunk_ms or 200), float(speed or 1.0))

                chunk_ms_val = max(20, float(chunk_ms or 200))
                speed_val = max(0.1, float(speed or 1.0))
                display_window_val = max(1.0, float(display_window or 8.0))

                for pid, p in enumerate(patients):
                    fs = float(p["header"].get("sampling_frequency", 250.0)) if p.get("header") else 250.0
                    self.state_manager.ensure_buffers_for_patient(pid, fs, display_window_val)

                selected_idxs = self.state_manager.get_selected_patient_indices(selected, patients)
                overlay = (overlay_mode == "overlay")

                if not selected_idxs:
                    main_fig = self.visualization_engine.create_empty_figure("No patients selected")
                    return main_fig, state, "", "", {'display': 'none'}, "", {'display': 'none'}, no_update

                pid = selected_idxs[0]
                if pid < 0 or pid >= len(patients):
                    main_fig = self.visualization_engine.create_empty_figure("Invalid patient selection")
                    return main_fig, state, "", "", {'display': 'none'}, "", {'display': 'none'}, no_update

                p = patients[pid]
                if "ecg" not in p or p["ecg"] is None:
                    main_fig = self.visualization_engine.create_empty_figure("No data for selected patient")
                    return main_fig, state, "", "", {'display': 'none'}, "", {'display': 'none'}, no_update

                if selected_channels and isinstance(selected_channels, (list, tuple)) and len(selected_channels) > 0:
                    channels_to_display = [ch for ch in selected_channels if ch in p["ecg"].columns]
                    if not channels_to_display:
                        main_fig = self.visualization_engine.create_empty_figure("Selected channels not found")
                        return main_fig, state, "", "", {'display': 'none'}, "", {'display': 'none'}, no_update
                else:
                    all_channels = [c for c in p["ecg"].columns if c.startswith("signal_")]
                    channels_to_display = all_channels[:min(3, len(all_channels))]
                    if not channels_to_display:
                        main_fig = self.visualization_engine.create_empty_figure("No channels available")
                        return main_fig, state, "", "", {'display': 'none'}, "", {'display': 'none'}, no_update

                fs = float(p.get("header", {}).get("sampling_frequency", 250.0))
                pos = int(state["pos"][pid]) if state and "pos" in state and pid < len(state["pos"]) else len(p["ecg"])

                win = int(display_window_val * fs)
                start = max(0, pos - win)
                original_segment_df = p["ecg"].iloc[start:pos]

                if original_segment_df.shape[0] < 2:
                    main_fig = self.visualization_engine.create_empty_figure("Not enough data in window")
                    return main_fig, state, "", "", {'display': 'none'}, "", {'display': 'none'}, no_update

                if domain == 'time':
                    current_segment_df = original_segment_df.copy()

                    if sampling_freq_time is not None:
                        try:
                            fs_user = float(sampling_freq_time)
                            if fs_user < fs and fs_user > 0:
                                step = int(round(fs / fs_user))
                                step = max(1, step)
                                if step > 1:
                                    current_segment_df = current_segment_df.iloc[::step]
                        except (ValueError, TypeError):
                            pass

                    unit = "mV" if self.state_manager.global_data.get("dataset_type", "ECG") == "ECG" else "µV"

                    prev_segment_df = None
                    if viz_type == "pingpong":
                        prev_start = max(0, start - win)
                        prev_end = start
                        prev_segment_df = p["ecg"].iloc[prev_start:prev_end] if prev_end > prev_start else None

                    main_fig = self.visualization_engine.make_time_domain_visualization(
                        viz_type, current_segment_df, channels_to_display,
                        p.get('name', 'Patient'), overlay, unit, prev_segment_df
                    )

                    time_card_style = {'display': 'block'}
                    nyquist_output_time = ""

                    if channels_to_display and not original_segment_df.empty:
                        first_channel_data = original_segment_df[channels_to_display[0]].values

                        _, _, _, _, f_max, aliasing_risk = self.aliasing_analyzer.calculate_fft_with_aliasing_analysis(
                            first_channel_data, fs, sampling_freq_time
                        )

                        if aliasing_risk and f_max is not None:
                            risk_level = aliasing_risk.get('risk_level', 'UNKNOWN')
                            risk_color = aliasing_risk.get('color', StyleManager.COLORS['text_secondary'])
                            current_sampling_rate = aliasing_risk.get('current_sampling_rate', sampling_freq_time)

                            nyquist_output_time = html.Div([
                                html.P(f"Signal's Max Frequency: {aliasing_risk.get('max_signal_frequency', 0):.1f} Hz",
                                       style={'margin': '0px', 'fontSize': '13px',
                                              'color': StyleManager.COLORS['text_primary']}),
                                html.P(f"Required Nyquist Rate: {aliasing_risk.get('nyquist_rate', 0):.1f} Hz",
                                       style={'margin': '4px 0px', 'fontSize': '13px',
                                              'color': StyleManager.COLORS['text_primary']}),
                                html.P(f"Target Sampling Rate: {current_sampling_rate:.1f} Hz",
                                       style={'margin': '4px 0px 8px 0px', 'fontSize': '13px',
                                              'color': StyleManager.COLORS['text_primary']}),
                                html.Div([
                                    html.Span("Status: ", style={'fontWeight': '600',
                                                                 'color': StyleManager.COLORS['text_primary']}),
                                    html.Span(risk_level, style={
                                        'color': 'white',
                                        'backgroundColor': risk_color,
                                        'padding': '4px 10px',
                                        'borderRadius': '6px',
                                        'fontWeight': '600',
                                        'fontSize': '12px'
                                    })
                                ])
                            ], style={
                                'padding': '16px',
                                'backgroundColor': StyleManager.COLORS['light'],
                                'borderRadius': '8px',
                                'border': f"1px solid {StyleManager.COLORS['border']}"
                            })

                    return main_fig, state, "", "", {'display': 'none'}, nyquist_output_time, time_card_style, no_update

                else:
                    prev_segment_df = None
                    if viz_type == "pingpong":
                        prev_start = max(0, start - win)
                        prev_end = start
                        prev_segment_df = p["ecg"].iloc[prev_start:prev_end] if prev_end > prev_start else None

                    main_fig = self.visualization_engine.make_frequency_domain_visualization(
                        viz_type, original_segment_df, channels_to_display,
                        p.get('name', 'Patient'), fs,
                        resampling_freq_slider,
                        overlay, prev_segment_df
                    )

                    freq_card_style = {'display': 'block'}
                    fft_time_output = ""
                    nyquist_output = ""

                    if channels_to_display and not original_segment_df.empty:
                        first_channel_data = original_segment_df[channels_to_display[0]].values

                        _, _, _, comp_time, f_max, aliasing_risk = self.aliasing_analyzer.calculate_fft_with_aliasing_analysis(
                            first_channel_data, fs, resampling_freq_slider
                        )

                        if comp_time is not None:
                            time_ms = comp_time * 1000
                            color = StyleManager.COLORS['info']
                            if time_ms > 50: color = StyleManager.COLORS['warning']
                            if time_ms > 100: color = StyleManager.COLORS['danger']
                            fft_time_output = html.Div([
                                html.Span("FFT Compute Time: ",
                                          style={'fontWeight': '600', 'color': StyleManager.COLORS['text_primary']}),
                                html.Span(f"{time_ms:.1f} ms",
                                          style={'color': color, 'fontSize': '18px', 'fontWeight': '700'})
                            ])

                        if aliasing_risk and f_max is not None and f_max > 0:
                            risk_level = aliasing_risk['risk_level']
                            risk_color = aliasing_risk['color']
                            current_sampling_rate = aliasing_risk.get('current_sampling_rate', resampling_freq_slider)

                            nyquist_output = html.Div([
                                html.P(f"Signal's Max Frequency: {f_max:.1f} Hz",
                                       style={'margin': '0px', 'fontSize': '13px',
                                              'color': StyleManager.COLORS['text_primary']}),
                                html.P(f"Required Nyquist Rate: {aliasing_risk['nyquist_rate']:.1f} Hz",
                                       style={'margin': '4px 0px', 'fontSize': '13px',
                                              'color': StyleManager.COLORS['text_primary']}),
                                html.P(f"Target Sampling Rate: {current_sampling_rate:.1f} Hz",
                                       style={'margin': '4px 0px 8px 0px', 'fontSize': '13px',
                                              'color': StyleManager.COLORS['text_primary']}),
                                html.Div([
                                    html.Span("Status: ", style={'fontWeight': '600',
                                                                 'color': StyleManager.COLORS['text_primary']}),
                                    html.Span(risk_level, style={
                                        'color': 'white',
                                        'backgroundColor': risk_color,
                                        'padding': '4px 10px',
                                        'borderRadius': '6px',
                                        'fontWeight': '600',
                                        'fontSize': '12px'
                                    })
                                ])
                            ], style={
                                'padding': '16px',
                                'backgroundColor': StyleManager.COLORS['light'],
                                'borderRadius': '8px',
                                'border': f"1px solid {StyleManager.COLORS['border']}"
                            })
                        elif aliasing_risk:
                            nyquist_output = html.Div([
                                html.P("Signal's Max Frequency: 0.0 Hz",
                                       style={'margin': '0px', 'fontSize': '13px',
                                              'color': StyleManager.COLORS['text_primary']}),
                                html.P("No significant signal detected in this window.",
                                       style={'margin': '4px 0px', 'fontSize': '13px',
                                              'color': StyleManager.COLORS['text_secondary']}),
                            ])

                    return main_fig, state, fft_time_output, nyquist_output, freq_card_style, "", {
                        'display': 'none'}, no_update

            except Exception as e:
                print(f"[combined_update] Error: {e}")
                import traceback
                traceback.print_exc()
                empty_fig = self.visualization_engine.create_empty_figure("Error occurred")
                return empty_fig, {"playing": False, "pos": [], "write_idx": []}, "Error", "", {
                    'display': 'none'}, "Error", {'display': 'none'}, no_update

    def run(self, debug=True, host="127.0.0.1", port=8052):
        self.app.run(debug=debug, host=host, port=port)


if __name__ == "__main__":
    medical_app = MedicalSignalApp()
    medical_app.run()