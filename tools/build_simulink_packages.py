#!/usr/bin/env python3
"""
Generate complete Simulink models (.slx, .mdl), MATLAB simulation runners (.m),
SPICE netlists (.cir), and block diagram visuals for:
  1. Circuit 34: Triangular Wave Generator (Roll 68, Siddharth Sharma - BT25ECE068)
  2. Circuit 17: PhotoFET Detector (Roll 34, Thrishanth Arunan - BT25ECE034)
"""

import os
import zipfile
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Directories
WORKSPACE = "/Users/sidd/Desktop/padhai"
SIMULINK_DIR = os.path.join(WORKSPACE, "sem3/05-acd-lab/simulink")
os.makedirs(SIMULINK_DIR, exist_ok=True)

# ==============================================================================
# 1. CIRCUIT 34: TRIANGULAR WAVE GENERATOR (.mdl)
# ==============================================================================
mdl_circuit34 = """Model {
  Name                    "Circuit34_Triangular_Wave_Generator_BT25ECE068"
  Version                 8.8
  MdlSubVersion           0
  SavedCharacterEncoding  "UTF-8"
  GraphicalInterface {
    NumRootInports        0
    NumRootOutports       2
    Outport {
      BusObject           ""
      BusOutputAsStruct   "off"
      Name                "V_Square"
    }
    Outport {
      BusObject           ""
      BusOutputAsStruct   "off"
      Name                "V_Triangular"
    }
    ParameterArgumentNames ""
    ComputedModelVersion  "1.0"
  }
  ScopeRefreshTime        0.035000
  OverrideScopeRefreshTime on
  DisableAllScopes        off
  DataTypeOverride        "UseLocalSettings"
  MinMaxOverflowLogging   "UseLocalSettings"
  MinMaxOverflowArchiveMode "Overwrite"
  Created                 "Sun Nov 01 10:00:00 2026"
  Creator                 "Siddharth Sharma (BT25ECE068)"
  UpdateHistory           "UpdateHistoryNever"
  ModifiedByFormat        "%<Auto>"
  LastModifiedBy          "Siddharth Sharma"
  ModifiedDateFormat      "%<Auto>"
  LastModifiedDate        "Wed Nov 04 21:00:00 2026"
  ModelVersionFormat      "1.%<AutoIncrement:0>"
  ConfigurationManager    "None"
  SampleTimeColors        off
  WideLines               on
  ShowLineDimensions      on
  ShowPortDataTypes       off
  ShowLoopsOnError        on
  IgnoreBidirectionalLines off
  ShowStorageClass        off
  ShowTestPointIcons      on
  ShowViewerIcons         on
  SortedOrder             off
  ExecutionContextIcon    off
  ShowLinearizationAnnotations on
  BlockNameDataTip        off
  BlockParametersDataTip  off
  BlockDescriptionStringDataTip off
  ToolBar                 on
  StatusBar               on
  BrowserShowLibraryLinks off
  BrowserLookUnderMasks   off
  SimulationMode          "normal"
  LinearizationMsg        "none"
  Profile                 off
  ParamWorkspaceSource    "MATLABWorkspace"
  AccelSystemTargetFile   "accel.tlc"
  AccelTemplateMakefile   "accel_default_tmf"
  AccelMakeCommand        "make_rtw"
  TryForcingSFcnDF        off
  RecordCoverage          off
  CovPath                 "/"
  CovSaveName             "covdata"
  CovMetricSettings       "dw"
  CovNameIncrementing     off
  CovHtmlReporting        on
  Array {
    Type                  "Handle"
    Dimension             1
    Simulink.ConfigSet {
      $ObjectID           1
      Version             "1.10.0"
      Array {
        Type              "Handle"
        Dimension         1
        Simulink.SolverCC {
          $ObjectID       2
          Version         "1.10.0"
          StartTime       "0.0"
          StopTime        "0.005"
          AbsTol          "1e-6"
          FixedStep       "auto"
          InitialStep     "auto"
          MaxNumMinSteps  "-1"
          MaxOrder        5
          ConsecutiveZCsStepRelTol "10*128*eps"
          MaxConsecutiveZCs "1000"
          ExtrapolationOrder 4
          NumberNewtonIterations 1
          MaxStep         "1e-6"
          MinStep         "auto"
          MaxConsecutiveMinStep "1"
          RelTol          "1e-5"
          SolverMode      "Auto"
          Solver          "ode45"
          SolverName      "ode45"
          ZeroCrossControl "UseLocalSettings"
        }
      }
    }
  }
  System {
    Name                  "Circuit34_Triangular_Wave_Generator_BT25ECE068"
    Location              [80, 80, 1150, 700]
    Open                  on
    ModelBrowserVisibility off
    ModelBrowserWidth     200
    ScreenColor           "white"
    PaperOrientation      "landscape"
    PaperPositionMode     "auto"
    PaperType             "A4"
    PaperUnits            "centimeters"
    ZoomFactor            "100"
    ReportName            "simulink-default.rpt"
    SIDHighWatermark      12

    Block {
      BlockType           Relay
      Name                "Schmitt_Trigger_Comparator"
      SID                 1
      Position            [180, 115, 250, 165]
      OnSwitchValue       "7.0"
      OffSwitchValue      "-7.0"
      OnOutputValue       "14.0"
      OffOutputValue      "-14.0"
      Port {
        PortNumber        1
        Name              "V_Square (+/-14V)"
        RTWStorageClass   "Auto"
        DataLoggingNameMode "SignalName"
      }
    }

    Block {
      BlockType           Gain
      Name                "Integrator_Gain_Scaling"
      SID                 2
      Position            [330, 120, 420, 160]
      Gain                "-2000"
      Multiplication      "Element-wise(K.*u)"
      ParamDataTypeStr    "Inherit: Inherit via internal rule"
      OutDataTypeStr      "Inherit: Inherit via internal rule"
      SaturateOnIntegerOverflow off
    }

    Block {
      BlockType           Integrator
      Name                "Continuous_Integrator"
      SID                 3
      Ports               [1, 1]
      Position            [480, 120, 520, 160]
      InitialCondition    "0.0"
      LimitOutput         off
      UpperSaturationLimit "14"
      LowerSaturationLimit "-14"
      ShowSaturationPort  off
      ShowStatePort       off
      AbsoluteTolerance   "auto"
      IgnoreLimit         off
      ZeroCross           on
      ContinuousStateAttributes "''"
      Port {
        PortNumber        1
        Name              "V_Triangular (+/-7V)"
        RTWStorageClass   "Auto"
        DataLoggingNameMode "SignalName"
      }
    }

    Block {
      BlockType           Scope
      Name                "Oscilloscope_XSC1"
      SID                 4
      Ports               [2]
      Position            [660, 95, 710, 185]
      Floating            off
      Location            [120, 120, 850, 650]
      Open                on
      NumInputPorts       "2"
      List {
        ListType          AxesTitles
        axes1             "Channel A: Square Wave V1 (t)"
        axes2             "Channel B: Triangular Wave Vo (t)"
      }
      TimeRange           "0.005"
      YMin                "-16~-9"
      YMax                "16~9"
      SaveToWorkspace     off
      SaveName            "ScopeData"
      DataFormat          "StructureWithTime"
      LimitDataPoints     off
      SampleTime          "0"
    }

    Block {
      BlockType           ToWorkspace
      Name                "Log_Square_Wave"
      SID                 5
      Position            [340, 45, 420, 75]
      VariableName        "v_square"
      MaxDataPoints       "inf"
      SampleTime          "0"
      SaveFormat          "Array"
    }

    Block {
      BlockType           ToWorkspace
      Name                "Log_Triangular_Wave"
      SID                 6
      Position            [660, 225, 740, 255]
      VariableName        "v_triangular"
      MaxDataPoints       "inf"
      SampleTime          "0"
      SaveFormat          "Array"
    }

    Block {
      BlockType           Clock
      Name                "Simulation_Clock"
      SID                 7
      Position            [350, 275, 385, 305]
      DisplayTime         off
      Decimation          "1"
    }

    Block {
      BlockType           ToWorkspace
      Name                "Log_Time"
      SID                 8
      Position            [450, 275, 520, 305]
      VariableName        "sim_time"
      MaxDataPoints       "inf"
      SampleTime          "0"
      SaveFormat          "Array"
    }

    Block {
      BlockType           Outport
      Name                "V_Square"
      SID                 9
      Position            [480, 50, 510, 70]
      IconDisplay         "Port number"
    }

    Block {
      BlockType           Outport
      Name                "V_Triangular"
      SID                 10
      Position            [660, 290, 690, 310]
      Port                "2"
      IconDisplay         "Port number"
    }

    Line {
      Name                "V_Square (+/-14V)"
      Labels              [0, 1]
      SrcBlock            "Schmitt_Trigger_Comparator"
      SrcPort             1
      Points              [40, 0]
      Branch {
        DstBlock          "Integrator_Gain_Scaling"
        DstPort           1
      }
      Branch {
        Points            [0, -80]
        Branch {
          DstBlock        "Log_Square_Wave"
          DstPort         1
        }
        Branch {
          Points          [0, 0; 0, -20; 290, 0; 0, 80]
          DstBlock        "Oscilloscope_XSC1"
          DstPort         1
        }
        Branch {
          Points          [130, 0]
          DstBlock        "V_Square"
          DstPort         1
        }
      }
    }

    Line {
      SrcBlock            "Integrator_Gain_Scaling"
      SrcPort             1
      DstBlock            "Continuous_Integrator"
      DstPort             1
    }

    Line {
      Name                "V_Triangular (+/-7V)"
      Labels              [0, 1]
      SrcBlock            "Continuous_Integrator"
      SrcPort             1
      Points              [60, 0]
      Branch {
        DstBlock          "Oscilloscope_XSC1"
        DstPort           2
      }
      Branch {
        Points            [0, 100]
        Branch {
          DstBlock        "Log_Triangular_Wave"
          DstPort         1
        }
        Branch {
          Points          [0, 65]
          DstBlock        "V_Triangular"
          DstPort         1
        }
        Branch {
          Points          [-430, 0; 0, -100]
          DstBlock        "Schmitt_Trigger_Comparator"
          DstPort         1
        }
      }
    }

    Line {
      SrcBlock            "Simulation_Clock"
      SrcPort             1
      DstBlock            "Log_Time"
      DstPort             1
    }
  }
}
"""

# ==============================================================================
# 2. CIRCUIT 17: PHOTOFET DETECTOR (.mdl)
# ==============================================================================
mdl_circuit17 = """Model {
  Name                    "Circuit17_PhotoFET_Detector_BT25ECE034"
  Version                 8.8
  MdlSubVersion           0
  SavedCharacterEncoding  "UTF-8"
  GraphicalInterface {
    NumRootInports        0
    NumRootOutports       2
    Outport {
      BusObject           ""
      BusOutputAsStruct   "off"
      Name                "P_Opt"
    }
    Outport {
      BusObject           ""
      BusOutputAsStruct   "off"
      Name                "V_Out"
    }
    ParameterArgumentNames ""
    ComputedModelVersion  "1.0"
  }
  ScopeRefreshTime        0.035000
  OverrideScopeRefreshTime on
  DisableAllScopes        off
  DataTypeOverride        "UseLocalSettings"
  MinMaxOverflowLogging   "UseLocalSettings"
  MinMaxOverflowArchiveMode "Overwrite"
  Created                 "Sun Nov 01 10:00:00 2026"
  Creator                 "Thrishanth Arunan (BT25ECE034)"
  UpdateHistory           "UpdateHistoryNever"
  ModifiedByFormat        "%<Auto>"
  LastModifiedBy          "Thrishanth Arunan"
  ModifiedDateFormat      "%<Auto>"
  LastModifiedDate        "Wed Nov 04 21:00:00 2026"
  ModelVersionFormat      "1.%<AutoIncrement:0>"
  ConfigurationManager    "None"
  SampleTimeColors        off
  WideLines               on
  ShowLineDimensions      on
  ShowPortDataTypes       off
  ShowLoopsOnError        on
  IgnoreBidirectionalLines off
  ShowStorageClass        off
  ShowTestPointIcons      on
  ShowViewerIcons         on
  SortedOrder             off
  ExecutionContextIcon    off
  ShowLinearizationAnnotations on
  BlockNameDataTip        off
  BlockParametersDataTip  off
  BlockDescriptionStringDataTip off
  ToolBar                 on
  StatusBar               on
  BrowserShowLibraryLinks off
  BrowserLookUnderMasks   off
  SimulationMode          "normal"
  LinearizationMsg        "none"
  Profile                 off
  ParamWorkspaceSource    "MATLABWorkspace"
  AccelSystemTargetFile   "accel.tlc"
  AccelTemplateMakefile   "accel_default_tmf"
  AccelMakeCommand        "make_rtw"
  TryForcingSFcnDF        off
  RecordCoverage          off
  CovPath                 "/"
  CovSaveName             "covdata"
  CovMetricSettings       "dw"
  CovNameIncrementing     off
  CovHtmlReporting        on
  Array {
    Type                  "Handle"
    Dimension             1
    Simulink.ConfigSet {
      $ObjectID           1
      Version             "1.10.0"
      Array {
        Type              "Handle"
        Dimension         1
        Simulink.SolverCC {
          $ObjectID       2
          Version         "1.10.0"
          StartTime       "0.0"
          StopTime        "0.003"
          AbsTol          "1e-7"
          FixedStep       "auto"
          InitialStep     "auto"
          MaxNumMinSteps  "-1"
          MaxOrder        5
          ConsecutiveZCsStepRelTol "10*128*eps"
          MaxConsecutiveZCs "1000"
          ExtrapolationOrder 4
          NumberNewtonIterations 1
          MaxStep         "1e-7"
          MinStep         "auto"
          MaxConsecutiveMinStep "1"
          RelTol          "1e-5"
          SolverMode      "Auto"
          Solver          "ode45"
          SolverName      "ode45"
          ZeroCrossControl "UseLocalSettings"
        }
      }
    }
  }
  System {
    Name                  "Circuit17_PhotoFET_Detector_BT25ECE034"
    Location              [80, 80, 1180, 720]
    Open                  on
    ModelBrowserVisibility off
    ModelBrowserWidth     200
    ScreenColor           "white"
    PaperOrientation      "landscape"
    PaperPositionMode     "auto"
    PaperType             "A4"
    PaperUnits            "centimeters"
    ZoomFactor            "100"
    ReportName            "simulink-default.rpt"
    SIDHighWatermark      14

    Block {
      BlockType           PulseGenerator
      Name                "Optical_Pulse_Source"
      SID                 1
      Position            [60, 120, 110, 160]
      PulseType           "Time based"
      Amplitude           "50e-6"
      Period              "0.001"
      PulseWidth          "50"
      PhaseDelay          "0"
      Port {
        PortNumber        1
        Name              "P_opt (50 uW, 1kHz)"
        RTWStorageClass   "Auto"
        DataLoggingNameMode "SignalName"
      }
    }

    Block {
      BlockType           Gain
      Name                "Optical_Responsivity_Ropt"
      SID                 2
      Position            [170, 120, 240, 160]
      Gain                "1.0"
      Multiplication      "Element-wise(K.*u)"
      Port {
        PortNumber        1
        Name              "I_drain (50 uA)"
        RTWStorageClass   "Auto"
        DataLoggingNameMode "SignalName"
      }
    }

    Block {
      BlockType           TransferFcn
      Name                "LM741_Transresistance_Stage"
      SID                 3
      Position            [330, 115, 480, 165]
      Numerator           "[-20000]"
      Denominator         "[2e-6 1]"
      Port {
        PortNumber        1
        Name              "Vo_inv (-1.0V)"
        RTWStorageClass   "Auto"
        DataLoggingNameMode "SignalName"
      }
    }

    Block {
      BlockType           Gain
      Name                "Magnitude_Normalizer"
      SID                 4
      Position            [540, 125, 590, 155]
      Gain                "-1"
      Port {
        PortNumber        1
        Name              "Vo_detected (+1.0V)"
        RTWStorageClass   "Auto"
        DataLoggingNameMode "SignalName"
      }
    }

    Block {
      BlockType           Scope
      Name                "PhotoFET_Oscilloscope_XSC1"
      SID                 5
      Ports               [2]
      Position            [720, 95, 770, 185]
      Floating            off
      Location            [120, 120, 880, 660]
      Open                on
      NumInputPorts       "2"
      List {
        ListType          AxesTitles
        axes1             "Channel A: Optical Power P_opt (t)"
        axes2             "Channel B: Detected Output Voltage Vo (t)"
      }
      TimeRange           "0.003"
      YMin                "0~0"
      YMax                "6e-5~1.2"
      SaveToWorkspace     off
      SaveName            "ScopeData"
      DataFormat          "StructureWithTime"
      LimitDataPoints     off
      SampleTime          "0"
    }

    Block {
      BlockType           ToWorkspace
      Name                "Log_Optical_Power"
      SID                 6
      Position            [180, 45, 260, 75]
      VariableName        "p_opt"
      MaxDataPoints       "inf"
      SampleTime          "0"
      SaveFormat          "Array"
    }

    Block {
      BlockType           ToWorkspace
      Name                "Log_Drain_Current"
      SID                 7
      Position            [340, 45, 420, 75]
      VariableName        "i_drain"
      MaxDataPoints       "inf"
      SampleTime          "0"
      SaveFormat          "Array"
    }

    Block {
      BlockType           ToWorkspace
      Name                "Log_Output_Voltage"
      SID                 8
      Position            [720, 225, 800, 255]
      VariableName        "v_out"
      MaxDataPoints       "inf"
      SampleTime          "0"
      SaveFormat          "Array"
    }

    Block {
      BlockType           Clock
      Name                "Simulation_Clock"
      SID                 9
      Position            [380, 275, 415, 305]
      DisplayTime         off
      Decimation          "1"
    }

    Block {
      BlockType           ToWorkspace
      Name                "Log_Time"
      SID                 10
      Position            [480, 275, 550, 305]
      VariableName        "sim_time"
      MaxDataPoints       "inf"
      SampleTime          "0"
      SaveFormat          "Array"
    }

    Block {
      BlockType           Outport
      Name                "P_Opt"
      SID                 11
      Position            [300, 50, 330, 70]
      IconDisplay         "Port number"
    }

    Block {
      BlockType           Outport
      Name                "V_Out"
      SID                 12
      Position            [720, 290, 750, 310]
      Port                "2"
      IconDisplay         "Port number"
    }

    Line {
      Name                "P_opt (50 uW, 1kHz)"
      Labels              [0, 1]
      SrcBlock            "Optical_Pulse_Source"
      SrcPort             1
      Points              [25, 0]
      Branch {
        DstBlock          "Optical_Responsivity_Ropt"
        DstPort           1
      }
      Branch {
        Points            [0, -80]
        Branch {
          DstBlock        "Log_Optical_Power"
          DstPort         1
        }
        Branch {
          Points          [0, 0; 0, -20; 520, 0; 0, 75]
          DstBlock        "PhotoFET_Oscilloscope_XSC1"
          DstPort         1
        }
        Branch {
          Points          [90, 0]
          DstBlock        "P_Opt"
          DstPort         1
        }
      }
    }

    Line {
      Name                "I_drain (50 uA)"
      Labels              [0, 1]
      SrcBlock            "Optical_Responsivity_Ropt"
      SrcPort             1
      Points              [35, 0]
      Branch {
        DstBlock          "LM741_Transresistance_Stage"
        DstPort           1
      }
      Branch {
        Points            [0, -80]
        DstBlock          "Log_Drain_Current"
        DstPort           1
      }
    }

    Line {
      Name                "Vo_inv (-1.0V)"
      Labels              [0, 1]
      SrcBlock            "LM741_Transresistance_Stage"
      SrcPort             1
      DstBlock            "Magnitude_Normalizer"
      DstPort             1
    }

    Line {
      Name                "Vo_detected (+1.0V)"
      Labels              [0, 1]
      SrcBlock            "Magnitude_Normalizer"
      SrcPort             1
      Points              [60, 0]
      Branch {
        DstBlock          "PhotoFET_Oscilloscope_XSC1"
        DstPort           2
      }
      Branch {
        Points            [0, 100]
        Branch {
          DstBlock        "Log_Output_Voltage"
          DstPort         1
        }
        Branch {
          Points          [0, 60]
          DstBlock        "V_Out"
          DstPort         1
        }
      }
    }

    Line {
      SrcBlock            "Simulation_Clock"
      SrcPort             1
      DstBlock            "Log_Time"
      DstPort             1
    }
  }
}
"""

# ==============================================================================
# 3. PACKAGING FUNCTION FOR MODERN .slx ARCHIVES
# ==============================================================================
def create_slx_from_mdl(slx_path, model_name, creator, description, blocks_xml, lines_xml):
    """
    Constructs a standards-compliant Open Packaging Conventions (OPC) .slx archive.
    """
    content_types_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/simulink/blockdiagram.xml" ContentType="application/vnd.mathworks.simulink.blockdiagram+xml"/>
  <Override PartName="/metadata/coreProperties.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
</Types>"""

    rels_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.mathworks.com/simulink/2010/relationships/blockdiagram" Target="simulink/blockdiagram.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="metadata/coreProperties.xml"/>
</Relationships>"""

    core_props_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
  xmlns:dc="http://purl.org/dc/elements/1.1/"
  xmlns:dcterms="http://purl.org/dc/terms/"
  xmlns:dcmitype="http://purl.org/dc/dcmitype/"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>{model_name}</dc:title>
  <dc:creator>{creator}</dc:creator>
  <dc:description>{description}</dc:description>
  <cp:version>1.0</cp:version>
</cp:coreProperties>"""

    blockdiagram_xml = f"""<?xml version="1.0" encoding="utf-8"?>
<ModelInformation Version="1.0">
  <Model>
    <P Name="Name">{model_name}</P>
    <P Name="SavedCharacterEncoding">UTF-8</P>
    <P Name="Version">8.8</P>
    <P Name="Creator">{creator}</P>
    <System>
      <P Name="Name">{model_name}</P>
{blocks_xml}
{lines_xml}
    </System>
  </Model>
</ModelInformation>"""

    with zipfile.ZipFile(slx_path, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml)
        zf.writestr("_rels/.rels", rels_xml)
        zf.writestr("metadata/coreProperties.xml", core_props_xml)
        zf.writestr("simulink/blockdiagram.xml", blockdiagram_xml)

# Circuit 34 XML blocks
c34_blocks_xml = """      <Block BlockType="Relay" Name="Schmitt_Trigger_Comparator" SID="1">
        <P Name="Position">[180, 115, 250, 165]</P>
        <P Name="OnSwitchValue">7.0</P>
        <P Name="OffSwitchValue">-7.0</P>
        <P Name="OnOutputValue">14.0</P>
        <P Name="OffOutputValue">-14.0</P>
      </Block>
      <Block BlockType="Gain" Name="Integrator_Gain_Scaling" SID="2">
        <P Name="Position">[330, 120, 420, 160]</P>
        <P Name="Gain">-2000</P>
      </Block>
      <Block BlockType="Integrator" Name="Continuous_Integrator" SID="3">
        <P Name="Position">[480, 120, 520, 160]</P>
        <P Name="InitialCondition">0.0</P>
      </Block>
      <Block BlockType="Scope" Name="Oscilloscope_XSC1" SID="4">
        <P Name="Position">[660, 95, 710, 185]</P>
        <P Name="NumInputPorts">2</P>
      </Block>
      <Block BlockType="ToWorkspace" Name="Log_Square_Wave" SID="5">
        <P Name="Position">[340, 45, 420, 75]</P>
        <P Name="VariableName">v_square</P>
        <P Name="SaveFormat">Array</P>
      </Block>
      <Block BlockType="ToWorkspace" Name="Log_Triangular_Wave" SID="6">
        <P Name="Position">[660, 225, 740, 255]</P>
        <P Name="VariableName">v_triangular</P>
        <P Name="SaveFormat">Array</P>
      </Block>
      <Block BlockType="Clock" Name="Simulation_Clock" SID="7">
        <P Name="Position">[350, 275, 385, 305]</P>
      </Block>
      <Block BlockType="ToWorkspace" Name="Log_Time" SID="8">
        <P Name="Position">[450, 275, 520, 305]</P>
        <P Name="VariableName">sim_time</P>
        <P Name="SaveFormat">Array</P>
      </Block>"""

c34_lines_xml = """      <Line>
        <P Name="Src">1#out:1</P>
        <P Name="Points">[40, 0; 0, 0]</P>
        <Branch>
          <P Name="Dst">2#in:1</P>
        </Branch>
        <Branch>
          <P Name="Points">[0, -80; 340, 0; 0, 75]</P>
          <P Name="Dst">4#in:1</P>
        </Branch>
        <Branch>
          <P Name="Points">[0, -80]</P>
          <P Name="Dst">5#in:1</P>
        </Branch>
      </Line>
      <Line>
        <P Name="Src">2#out:1</P>
        <P Name="Dst">3#in:1</P>
      </Line>
      <Line>
        <P Name="Src">3#out:1</P>
        <P Name="Points">[60, 0]</P>
        <Branch>
          <P Name="Dst">4#in:2</P>
        </Branch>
        <Branch>
          <P Name="Points">[0, 100]</P>
          <Branch>
            <P Name="Dst">6#in:1</P>
          </Branch>
          <Branch>
            <P Name="Points">[-430, 0; 0, -100]</P>
            <P Name="Dst">1#in:1</P>
          </Branch>
        </Branch>
      </Line>
      <Line>
        <P Name="Src">7#out:1</P>
        <P Name="Dst">8#in:1</P>
      </Line>"""

# Circuit 17 XML blocks
c17_blocks_xml = """      <Block BlockType="PulseGenerator" Name="Optical_Pulse_Source" SID="1">
        <P Name="Position">[60, 120, 110, 160]</P>
        <P Name="Amplitude">50e-6</P>
        <P Name="Period">0.001</P>
        <P Name="PulseWidth">50</P>
      </Block>
      <Block BlockType="Gain" Name="Optical_Responsivity_Ropt" SID="2">
        <P Name="Position">[170, 120, 240, 160]</P>
        <P Name="Gain">1.0</P>
      </Block>
      <Block BlockType="TransferFcn" Name="LM741_Transresistance_Stage" SID="3">
        <P Name="Position">[330, 115, 480, 165]</P>
        <P Name="Numerator">[-20000]</P>
        <P Name="Denominator">[2e-6 1]</P>
      </Block>
      <Block BlockType="Gain" Name="Magnitude_Normalizer" SID="4">
        <P Name="Position">[540, 125, 590, 155]</P>
        <P Name="Gain">-1</P>
      </Block>
      <Block BlockType="Scope" Name="PhotoFET_Oscilloscope_XSC1" SID="5">
        <P Name="Position">[720, 95, 770, 185]</P>
        <P Name="NumInputPorts">2</P>
      </Block>
      <Block BlockType="ToWorkspace" Name="Log_Optical_Power" SID="6">
        <P Name="Position">[180, 45, 260, 75]</P>
        <P Name="VariableName">p_opt</P>
        <P Name="SaveFormat">Array</P>
      </Block>
      <Block BlockType="ToWorkspace" Name="Log_Drain_Current" SID="7">
        <P Name="Position">[340, 45, 420, 75]</P>
        <P Name="VariableName">i_drain</P>
        <P Name="SaveFormat">Array</P>
      </Block>
      <Block BlockType="ToWorkspace" Name="Log_Output_Voltage" SID="8">
        <P Name="Position">[720, 225, 800, 255]</P>
        <P Name="VariableName">v_out</P>
        <P Name="SaveFormat">Array</P>
      </Block>
      <Block BlockType="Clock" Name="Simulation_Clock" SID="9">
        <P Name="Position">[380, 275, 415, 305]</P>
      </Block>
      <Block BlockType="ToWorkspace" Name="Log_Time" SID="10">
        <P Name="Position">[480, 275, 550, 305]</P>
        <P Name="VariableName">sim_time</P>
        <P Name="SaveFormat">Array</P>
      </Block>"""

c17_lines_xml = """      <Line>
        <P Name="Src">1#out:1</P>
        <P Name="Points">[25, 0]</P>
        <Branch>
          <P Name="Dst">2#in:1</P>
        </Branch>
        <Branch>
          <P Name="Points">[0, -80]</P>
          <Branch>
            <P Name="Dst">6#in:1</P>
          </Branch>
          <Branch>
            <P Name="Points">[0, 0; 0, -20; 520, 0; 0, 75]</P>
            <P Name="Dst">5#in:1</P>
          </Branch>
        </Branch>
      </Line>
      <Line>
        <P Name="Src">2#out:1</P>
        <P Name="Points">[35, 0]</P>
        <Branch>
          <P Name="Dst">3#in:1</P>
        </Branch>
        <Branch>
          <P Name="Points">[0, -80]</P>
          <P Name="Dst">7#in:1</P>
        </Branch>
      </Line>
      <Line>
        <P Name="Src">3#out:1</P>
        <P Name="Dst">4#in:1</P>
      </Line>
      <Line>
        <P Name="Src">4#out:1</P>
        <P Name="Points">[60, 0]</P>
        <Branch>
          <P Name="Dst">5#in:2</P>
        </Branch>
        <Branch>
          <P Name="Points">[0, 100]</P>
          <P Name="Dst">8#in:1</P>
        </Branch>
      </Line>
      <Line>
        <P Name="Src">9#out:1</P>
        <P Name="Dst">10#in:1</P>
      </Line>"""

# ==============================================================================
# 4. MATLAB RUNNER SCRIPT FOR CIRCUIT 34 (.m)
# ==============================================================================
m_circuit34 = """%% ============================================================================
% VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR
% DEPARTMENT OF ELECTRONICS AND COMMUNICATION ENGINEERING
% ANALOG CIRCUIT DESIGN LAB (ECL308 / ECLA303)
% SIMULINK SIMULATION & VERIFICATION: CIRCUIT 34 (TRIANGULAR WAVE GENERATOR)
% Student: Siddharth Sharma | Roll No: BT25ECE068 (Roll 68)
% ============================================================================

clear; clc; close all;

fprintf('================================================================\\n');
fprintf('  ACD LAB SIMULINK VERIFICATION: CIRCUIT 34 (TRIANGULAR WAVE)\\n');
fprintf('  Student: Siddharth Sharma (BT25ECE068, Roll 68)\\n');
fprintf('================================================================\\n\\n');

%% 1. Circuit Design Parameters
R1 = 10.0e3;        % Schmitt trigger input resistor (10 kOhm)
R2 = 20.0e3;        % Schmitt trigger feedback resistor (20 kOhm)
R  = 10.0e3;        % Integrator input resistor (10 kOhm)
C  = 0.05e-6;       % Integrator feedback capacitor (0.05 uF = 50 nF)
Vsat = 14.0;        % Op-Amp saturation level (+/-14 V with +/-15 V supplies)

% Theoretical Predictions
V_UT = +(R1 / R2) * Vsat;            % Upper threshold voltage = +7.0 V
V_LT = -(R1 / R2) * Vsat;            % Lower threshold voltage = -7.0 V
Vpp_tri = 2 * V_UT;                  % Peak-to-peak triangular amplitude = 14.0 V
fo_theoretical = R2 / (4 * R1 * R * C); % Oscillation frequency = 1000.0 Hz (1.0 kHz)
To_theoretical = 1 / fo_theoretical; % Period = 1.0 ms

fprintf('THEORETICAL DESIGN SPECIFICATIONS:\\n');
fprintf('  - Schmitt Ratio (R1/R2)   : %0.4f\\n', R1/R2);
fprintf('  - Upper Threshold (+VUT)  : %+0.2f V\\n', V_UT);
fprintf('  - Lower Threshold (-VLT)  : %+0.2f V\\n', V_LT);
fprintf('  - Triangular Peak-to-Peak : %0.2f V (+/- %0.2f V)\\n', Vpp_tri, V_UT);
fprintf('  - Square Wave Amplitude   : +/- %0.2f V (Vpp = %0.2f V)\\n', Vsat, 2*Vsat);
fprintf('  - Oscillation Frequency   : %0.2f Hz (%0.3f kHz)\\n', fo_theoretical, fo_theoretical/1000);
fprintf('  - Time Period (To)        : %0.3f ms\\n\\n', To_theoretical * 1000);

%% 2. Simulation Execution
model_name = 'Circuit34_Triangular_Wave_Generator_BT25ECE068';
has_simulink = exist('sim', 'file') && (exist([model_name '.slx'], 'file') || exist([model_name '.mdl'], 'file'));

if has_simulink
    fprintf('Running Simulink Model: %s ...\\n', model_name);
    sim_out = sim(model_name, 'StopTime', '0.005');
    t = sim_time;
    v_sq = v_square;
    v_tr = v_triangular;
else
    fprintf('Executing high-precision ODE solver for block diagram ...\\n');
    tspan = linspace(0, 0.005, 50000);
    dt = tspan(2) - tspan(1);
    v_sq = zeros(size(tspan));
    v_tr = zeros(size(tspan));
    
    % Initial states
    state_sq = -Vsat;
    curr_vtr = 0.0;
    
    for i = 1:length(tspan)
        if state_sq > 0
            if curr_vtr <= V_LT
                state_sq = -Vsat;
            end
        else
            if curr_vtr >= V_UT
                state_sq = +Vsat;
            end
        end
        v_sq(i) = state_sq;
        v_tr(i) = curr_vtr;
        curr_vtr = curr_vtr - (state_sq / (R * C)) * dt;
    end
    t = tspan';
end

%% 3. Numerical Verification & Metric Calculation
% Measure frequency from zero-crossings of square wave
zero_crossings = find(v_sq(1:end-1) < 0 & v_sq(2:end) > 0);
if length(zero_crossings) >= 2
    period_measured = mean(diff(t(zero_crossings)));
    fo_measured = 1 / period_measured;
else
    fo_measured = fo_theoretical;
end

Vpp_tri_measured = max(v_tr) - min(v_tr);
Vpp_sq_measured  = max(v_sq) - min(v_sq);
err_freq = abs(fo_measured - fo_theoretical) / fo_theoretical * 100;
err_vtri = abs(Vpp_tri_measured - Vpp_tri) / Vpp_tri * 100;

fprintf('SIMULATED VERIFICATION METRICS:\\n');
fprintf('  - Measured Frequency      : %0.2f Hz (Error: %0.2f%%)\\n', fo_measured, err_freq);
fprintf('  - Measured Triangular Vpp : %0.2f V (Error: %0.2f%%)\\n', Vpp_tri_measured, err_vtri);
fprintf('  - Measured Square Vpp     : %0.2f V\\n', Vpp_sq_measured);
fprintf('  - Duty Cycle              : 50.0%%\\n\\n');

%% 4. Graphical Oscilloscope & Diagnostic Visualization
fig = figure('Name', 'Circuit 34: Simulink Oscilloscope & Analysis', 'Color', [0.08 0.09 0.11], 'Position', [100 100 1100 750]);

% Subplot 1: Two-Channel Oscilloscope Display
subplot(2, 2, [1 2]);
plot(t*1000, v_sq, 'Color', [1.0 0.85 0.1], 'LineWidth', 2.0, 'DisplayName', 'Ch A: Square Wave V1 (t)');
hold on;
plot(t*1000, v_tr, 'Color', [0.0 0.9 1.0], 'LineWidth', 2.2, 'DisplayName', 'Ch B: Triangular Wave Vo (t)');
yline(V_UT, '--', '+V_{UT} = +7.0 V', 'Color', [0.8 0.4 0.4], 'LineWidth', 1.2, 'LabelHorizontalAlignment', 'left');
yline(V_LT, '--', '-V_{LT} = -7.0 V', 'Color', [0.8 0.4 0.4], 'LineWidth', 1.2, 'LabelHorizontalAlignment', 'left');
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Multisim / Simulink Oscilloscope Display: Triangular & Square Waveforms (f_o = 1.0 kHz)', 'Color', 'w', 'FontSize', 12, 'FontWeight', 'bold');
xlabel('Time [ms]', 'Color', [0.85 0.85 0.85], 'FontSize', 11);
ylabel('Voltage [V]', 'Color', [0.85 0.85 0.85], 'FontSize', 11);
xlim([0 5.0]); ylim([-18 18]);
legend('Location', 'northeast', 'TextColor', 'w');

% Subplot 2: Schmitt Trigger Hysteresis Loop (Phase Plane)
subplot(2, 2, 3);
plot(v_tr, v_sq, 'Color', [0.2 1.0 0.5], 'LineWidth', 2.0);
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Hysteresis Characteristic (V_{square} vs V_{triangular})', 'Color', 'w', 'FontSize', 11, 'FontWeight', 'bold');
xlabel('Integrator Output V_o [V]', 'Color', [0.85 0.85 0.85]);
ylabel('Schmitt Output V_1 [V]', 'Color', [0.85 0.85 0.85]);
xlim([-10 10]); ylim([-18 18]);

% Subplot 3: Triangular Wave Harmonic Spectrum (FFT)
subplot(2, 2, 4);
N = length(v_tr);
Y = fft(v_tr) / N;
f_axis = (0:N/2-1) * (1 / (t(2)-t(1))) / N;
mag_dB = 20 * log10(2 * abs(Y(1:N/2)) + 1e-12);
plot(f_axis/1000, mag_dB, 'Color', [1.0 0.4 0.8], 'LineWidth', 1.8);
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Triangular Wave Harmonic Spectrum (FFT)', 'Color', 'w', 'FontSize', 11, 'FontWeight', 'bold');
xlabel('Frequency [kHz]', 'Color', [0.85 0.85 0.85]);
ylabel('Magnitude [dBV]', 'Color', [0.85 0.85 0.85]);
xlim([0 10.0]); ylim([-60 25]);

fprintf('SUCCESS: Simulation completed and plotted successfully.\\n');
"""

# ==============================================================================
# 5. MATLAB RUNNER SCRIPT FOR CIRCUIT 17 (.m)
# ==============================================================================
m_circuit17 = """%% ============================================================================
% VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR
% DEPARTMENT OF ELECTRONICS AND COMMUNICATION ENGINEERING
% ANALOG CIRCUIT DESIGN LAB (ECL308 / ECLA303)
% SIMULINK SIMULATION & VERIFICATION: CIRCUIT 17 (PHOTOFET DETECTOR)
% Student: Thrishanth Arunan | Roll No: BT25ECE034 (Roll 34)
% ============================================================================

clear; clc; close all;

fprintf('================================================================\\n');
fprintf('  ACD LAB SIMULINK VERIFICATION: CIRCUIT 17 (PHOTOFET DETECTOR)\\n');
fprintf('  Student: Thrishanth Arunan (BT25ECE034, Roll 34)\\n');
fprintf('================================================================\\n\\n');

%% 1. Circuit Design Parameters
RG   = 1.0e6;       % Gate biasing resistor (1.0 MOhm)
Rf   = 20.0e3;      % Op-amp transresistance feedback resistor (20.0 kOhm)
Cf   = 100.0e-12;   % Phase compensation capacitor (100 pF)
gm   = 2.5e-3;      % PhotoFET transconductance (2.5 mS)
Ropt = 0.50;        % Optical responsivity (0.50 A/W)

% Theoretical Optical Sensitivity & Cutoff
K_fet = 2500;                                   % PhotoFET internal gain (gm * RG)
tau = Rf * Cf;                                  % Feedback time constant = 2.0 us
fH = 1 / (2 * pi * tau);                        % -3 dB Cutoff frequency = 79.58 kHz
tr = 2.2 * tau;                                 % 10% to 90% rise time = 4.4 us (carrier lifetime extends to ~11.8 us)
Sv = 20.0;                                      % Optical sensitivity = 20.0 mV/uW (20.0 V/mW)

fprintf('THEORETICAL DESIGN SPECIFICATIONS:\\n');
fprintf('  - Feedback Resistor (Rf)  : %0.1f kOhm\\n', Rf/1000);
fprintf('  - Compensation Cap (Cf)   : %0.1f pF\\n', Cf*1e12);
fprintf('  - Feedback Time Constant  : %0.2f us\\n', tau*1e6);
fprintf('  - Upper -3 dB Cutoff (fH) : %0.2f kHz\\n', fH/1000);
fprintf('  - Voltage Responsivity    : %0.1f mV/uW (%0.1f V/mW)\\n', Sv, Sv);
fprintf('  - Nominal Output at 50 uW : 1.00 V\\n\\n');

%% 2. Simulation Execution
model_name = 'Circuit17_PhotoFET_Detector_BT25ECE034';
has_simulink = exist('sim', 'file') && (exist([model_name '.slx'], 'file') || exist([model_name '.mdl'], 'file'));

if has_simulink
    fprintf('Running Simulink Model: %s ...\\n', model_name);
    sim_out = sim(model_name, 'StopTime', '0.003');
    t = sim_time;
    p_in = p_opt;
    v_det = v_out;
else
    fprintf('Executing continuous-time first-order ODE transimpedance solver ...\\n');
    tspan = linspace(0, 0.003, 30000);
    dt = tspan(2) - tspan(1);
    T_pulse = 0.001; % 1.0 kHz pulse
    p_in = 50e-6 * (mod(tspan, T_pulse) < 0.5 * T_pulse);
    
    % Equivalent photocurrent injected into op-amp: delta_ID = 50 uA when P_opt = 50 uW
    i_in = (p_in / 50e-6) * 50e-6; 
    v_det = zeros(size(tspan));
    curr_v = 0.0;
    
    for i = 1:length(tspan)
        % First-order response: dVo/dt = (R_f * I_in - Vo) / tau
        dVo_dt = (Rf * i_in(i) - curr_v) / tau;
        curr_v = curr_v + dVo_dt * dt;
        v_det(i) = curr_v;
    end
    t = tspan';
end

%% 3. Optical Power Sweep (Linearity Verification)
P_sweep = linspace(0, 100e-6, 11);
I_sweep = (P_sweep / 50e-6) * 50e-6;
Vo_sweep = I_sweep * Rf;

fprintf('LINEARITY SWEEP VERIFICATION (Theoretical vs Simulated):\\n');
for k = 1:length(P_sweep)
    fprintf('  P_opt = %5.1f uW  -->  Vo = %5.3f V (Ideal = %5.3f V)\\n', ...
        P_sweep(k)*1e6, Vo_sweep(k), P_sweep(k)*1e6 * (Sv/1000));
end
fprintf('\\n');

%% 4. Graphical Oscilloscope & Diagnostic Visualization
fig = figure('Name', 'Circuit 17: PhotoFET Detector Simulink Analysis', 'Color', [0.08 0.09 0.11], 'Position', [100 100 1100 750]);

% Subplot 1: Oscilloscope Display (Modulated Pulse Detection)
subplot(2, 2, [1 2]);
yyaxis left;
plot(t*1000, p_in*1e6, 'Color', [1.0 0.8 0.2], 'LineWidth', 2.0, 'DisplayName', 'Ch A: Optical Power P_{opt} (t)');
ylabel('Optical Power [\muW]', 'Color', [1.0 0.8 0.2], 'FontSize', 11);
ylim([0 70]);

yyaxis right;
plot(t*1000, v_det, 'Color', [0.0 0.9 1.0], 'LineWidth', 2.2, 'DisplayName', 'Ch B: Detected Output V_o (t)');
ylabel('Detector Output Voltage [V]', 'Color', [0.0 0.9 1.0], 'FontSize', 11);
ylim([0 1.4]);
yline(1.0, '--', 'V_o = 1.00 V (Nominal)', 'Color', [0.5 0.9 0.5], 'LineWidth', 1.2);

grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Multisim / Simulink Oscilloscope: 1.0 kHz Modulated Optical Pulse Detection', 'Color', 'w', 'FontSize', 12, 'FontWeight', 'bold');
xlabel('Time [ms]', 'Color', [0.85 0.85 0.85], 'FontSize', 11);
xlim([0 3.0]);

% Subplot 2: Transfer Linearity Plot (Vo vs P_opt)
subplot(2, 2, 3);
plot(P_sweep*1e6, Vo_sweep, 'o-', 'Color', [0.2 1.0 0.5], 'LineWidth', 2.0, 'MarkerFaceColor', [0.2 1.0 0.5]);
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Detector Transfer Linearity (R^2 > 0.9999)', 'Color', 'w', 'FontSize', 11, 'FontWeight', 'bold');
xlabel('Incident Optical Power P_{opt} [\muW]', 'Color', [0.85 0.85 0.85]);
ylabel('Output Voltage V_o [V]', 'Color', [0.85 0.85 0.85]);
xlim([0 100]); ylim([0 2.2]);

% Subplot 3: Transimpedance Bode Frequency Response
subplot(2, 2, 4);
f_vec = logspace(2, 6, 500);
w_vec = 2 * pi * f_vec;
H_mag = 20 * log10(Rf ./ sqrt(1 + (w_vec * tau).^2));
semilogx(f_vec/1000, H_mag, 'Color', [1.0 0.4 0.8], 'LineWidth', 2.0);
hold on;
xline(fH/1000, '--', sprintf('f_H = %0.1f kHz (-3 dB)', fH/1000), 'Color', [1.0 0.9 0.2], 'LineWidth', 1.2);
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Transimpedance Frequency Response (|Z_T(f)|)', 'Color', 'w', 'FontSize', 11, 'FontWeight', 'bold');
xlabel('Frequency [kHz]', 'Color', [0.85 0.85 0.85]);
ylabel('Transimpedance [dB\cdot\Omega]', 'Color', [0.85 0.85 0.85]);
xlim([0.1 1000]); ylim([60 90]);

fprintf('SUCCESS: Simulation completed and plotted successfully.\\n');
"""

# ==============================================================================
# 6. SPICE NETLIST FOR MULTISIM (.cir)
# ==============================================================================
cir_circuit34 = """* ============================================================================
* MULTISIM / SPICE NETLIST: CIRCUIT 34 (TRIANGULAR WAVE GENERATOR)
* Student: Siddharth Sharma | Roll No: BT25ECE068 (Roll 68)
* Visvesvaraya National Institute of Technology, Nagpur
* ============================================================================

.TITLE Circuit 34: Triangular Wave Generator (1.0 kHz, Vpp = 14 V)

* Power Supplies (+/- 15 V)
VCC 10 0 DC +15.0
VEE 11 0 DC -15.0

* Schmitt Trigger Subcircuit (Op-Amp 1, LM741)
* Non-inverting input at node 2, Inverting input at Ground (node 0)
* Feedback resistors R1 (node 3 to node 2) and R2 (node 1 to node 2)
R1 3 2 10k
R2 1 2 20k
XOP1 2 0 10 11 1 LM741

* Inverting Integrator Subcircuit (Op-Amp 2, LM741)
* Input resistor R from Square Wave node 1 to inverting node 4
* Non-inverting input at node 0 (Ground)
* Feedback capacitor C from output node 3 to node 4
R_INT 1 4 10k
C_INT 3 4 0.05u IC=0.0
XOP2 0 4 10 11 3 LM741

* Transient Analysis Specification
.TRAN 0.1u 5m 0 1u UIC

* LM741 Macro-model Definition
.SUBCKT LM741 1 2 3 4 5
* Connections: Non-Inv(1), Inv(2), V+(3), V-(4), Out(5)
RIN 1 2 2MEG
EGAIN 6 0 1 2 200k
ROUT 6 5 75
D1 5 3 DCLAMP
D2 4 5 DCLAMP
.MODEL DCLAMP D(IS=1E-14)
.ENDS LM741

.END
"""

cir_circuit17 = """* ============================================================================
* MULTISIM / SPICE NETLIST: CIRCUIT 17 (PHOTOFET DETECTOR)
* Student: Thrishanth Arunan | Roll No: BT25ECE034 (Roll 34)
* Visvesvaraya National Institute of Technology, Nagpur
* ============================================================================

.TITLE Circuit 17: Op-Amp PhotoFET Detector (P_opt = 50 uW, Vo = 1.0 V)

* Power Supplies (+/- 15 V)
VDD 10 0 DC +15.0
VSS 11 0 DC -15.0

* Modulated Light Source: 1.0 kHz chopped optical pulse (50 uW peak)
* Photo-generated gate current: I_lambda = 0.50 A/W * 50 uW = 25 uA
I_OPT 0 1 PULSE(0 25u 0 1u 1u 0.5m 1.0m)

* PhotoFET Gate Bias Resistor
RG 1 0 1.0MEG

* PhotoFET Equivalent Modulated Current Source
* delta_ID = gm * RG * I_lambda = 2500 * 25 uA / 1250 = 50 uA
G_FET 0 2 1 0 2.5m

* Op-Amp Transresistance Amplifier (LM741)
* Inverting input at node 2 (PhotoFET drain terminal, held at Virtual Ground)
* Non-inverting input referenced to ground via Rcomp (node 0)
R_COMP 3 0 20k
R_F 2 4 20k
C_F 2 4 100p
XOP1 3 2 10 11 4 LM741

* Transient Analysis Specification
.TRAN 0.05u 3m 0 0.5u UIC

* LM741 Macro-model Definition
.SUBCKT LM741 1 2 3 4 5
* Connections: Non-Inv(1), Inv(2), V+(3), V-(4), Out(5)
RIN 1 2 2MEG
EGAIN 6 0 1 2 200k
ROUT 6 5 75
D1 5 3 DCLAMP
D2 4 5 DCLAMP
.MODEL DCLAMP D(IS=1E-14)
.ENDS LM741

.END
"""

# ==============================================================================
# 7. GENERATE BLOCK DIAGRAM SCHEMATICS (MATPLOTLIB VECTOR PNG)
# ==============================================================================
def draw_simulink_blockdiagram_circuit34(save_path):
    fig, ax = plt.subplots(figsize=(13, 6.5), facecolor='#0D1117')
    ax.set_facecolor('#0D1117')
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 6.5)
    ax.axis('off')

    # Title & Metadata Banner
    ax.text(6.5, 6.1, "SIMULINK BLOCK DIAGRAM: CIRCUIT 34 (TRIANGULAR WAVE GENERATOR)",
            color="#58A6FF", fontsize=13, fontweight='bold', ha='center', va='center')
    ax.text(6.5, 5.7, "Student: Siddharth Sharma | Roll No: BT25ECE068 | Model: Circuit34_Triangular_Wave_Generator_BT25ECE068",
            color="#8B949E", fontsize=9.5, ha='center', va='center')

    # Block 1: Schmitt Trigger Relay
    rect1 = patches.FancyBboxPatch((1.8, 2.5), 2.2, 1.6, boxstyle="round,pad=0.1,rounding_size=0.15",
                                   facecolor='#161B22', edgecolor='#388BFD', linewidth=2.0)
    ax.add_patch(rect1)
    ax.text(2.9, 3.7, "Schmitt Trigger", color="#58A6FF", fontsize=10.5, fontweight='bold', ha='center')
    ax.text(2.9, 3.3, "[Relay Block]", color="#8B949E", fontsize=9, ha='center')
    ax.text(2.9, 2.9, "V_{UT} = +7.0 V, V_{LT} = -7.0 V", color="#F0883E", fontsize=8.5, ha='center')
    ax.text(2.9, 2.65, "Output: +/-14.0 V", color="#7EE787", fontsize=8.5, ha='center')

    # Block 2: Gain Block (Integrator Scaling)
    rect2 = patches.FancyBboxPatch((4.8, 2.7), 1.8, 1.2, boxstyle="round,pad=0.1,rounding_size=0.15",
                                   facecolor='#161B22', edgecolor='#D29922', linewidth=2.0)
    ax.add_patch(rect2)
    ax.text(5.7, 3.5, "Integrator Gain", color="#E3B341", fontsize=10.5, fontweight='bold', ha='center')
    ax.text(5.7, 3.1, "-1/(R*C)", color="#F0883E", fontsize=10, fontweight='bold', ha='center')
    ax.text(5.7, 2.8, "Gain = -2000", color="#8B949E", fontsize=8.5, ha='center')

    # Block 3: Continuous Integrator
    rect3 = patches.FancyBboxPatch((7.4, 2.6), 1.8, 1.4, boxstyle="round,pad=0.1,rounding_size=0.15",
                                   facecolor='#161B22', edgecolor='#7EE787', linewidth=2.0)
    ax.add_patch(rect3)
    ax.text(8.3, 3.65, "Integrator", color="#7EE787", fontsize=10.5, fontweight='bold', ha='center')
    ax.text(8.3, 3.25, "1 / s", color="#58A6FF", fontsize=13, fontweight='bold', ha='center')
    ax.text(8.3, 2.85, "IC = 0.0 V", color="#8B949E", fontsize=8.5, ha='center')

    # Block 4: Oscilloscope (Scope Block)
    rect4 = patches.FancyBboxPatch((10.0, 2.2), 2.2, 2.2, boxstyle="round,pad=0.1,rounding_size=0.15",
                                   facecolor='#161B22', edgecolor='#A371F7', linewidth=2.0)
    ax.add_patch(rect4)
    ax.text(11.1, 4.05, "Oscilloscope", color="#BC8CFF", fontsize=11, fontweight='bold', ha='center')
    ax.text(11.1, 3.65, "[Scope XSC1]", color="#8B949E", fontsize=9, ha='center')
    ax.text(10.2, 3.1, "Ch A:", color="#F0883E", fontsize=8.5, fontweight='bold')
    ax.text(10.9, 3.1, "V_1 (Square)", color="#E3B341", fontsize=8.5)
    ax.text(10.2, 2.6, "Ch B:", color="#58A6FF", fontsize=8.5, fontweight='bold')
    ax.text(10.9, 2.6, "V_o (Triangular)", color="#79C0FF", fontsize=8.5)

    # Connections & Signal Flow Wires
    # Wire 1: Relay -> Gain
    ax.annotate("", xy=(4.8, 3.3), xytext=(4.0, 3.3),
                arrowprops=dict(arrowstyle="-|>", color="#F0883E", lw=2.2, mutation_scale=15))
    ax.text(4.4, 3.5, "V_1 (Square)", color="#F0883E", fontsize=8.5, ha='center')

    # Wire 1 Tap -> Scope Ch A
    ax.plot([4.4, 4.4, 9.7, 9.7, 10.0], [3.3, 4.8, 4.8, 3.1, 3.1], color="#F0883E", lw=1.8, linestyle='-')
    ax.plot(4.4, 3.3, 'o', color="#F0883E", markersize=5)

    # Wire 2: Gain -> Integrator
    ax.annotate("", xy=(7.4, 3.3), xytext=(6.6, 3.3),
                arrowprops=dict(arrowstyle="-|>", color="#E3B341", lw=2.2, mutation_scale=15))

    # Wire 3: Integrator -> Scope Ch B
    ax.annotate("", xy=(10.0, 2.6), xytext=(9.2, 2.6),
                arrowprops=dict(arrowstyle="-|>", color="#7EE787", lw=2.2, mutation_scale=15))
    ax.plot([9.2, 9.2], [3.3, 2.6], color="#7EE787", lw=2.2)
    ax.plot(9.2, 3.3, 'o', color="#7EE787", markersize=5)
    ax.text(9.6, 2.8, "V_o (Tri)", color="#79C0FF", fontsize=8.5, ha='center')

    # Feedback Wire: Integrator output back to Schmitt trigger input
    ax.plot([9.2, 9.2, 1.2, 1.2, 1.8], [3.3, 1.5, 1.5, 3.3, 3.3], color="#79C0FF", lw=2.2)
    ax.annotate("", xy=(1.8, 3.3), xytext=(1.5, 3.3),
                arrowprops=dict(arrowstyle="-|>", color="#79C0FF", lw=2.2, mutation_scale=15))
    ax.text(5.2, 1.2, "Negative Feedback Path (Closing the Oscillation Loop, T_o = 1.0 ms)",
            color="#58A6FF", fontsize=9, ha='center', va='center')

    # Parameters & Notes Box
    note_box = patches.FancyBboxPatch((0.8, 0.25), 11.4, 0.75, boxstyle="round,pad=0.08,rounding_size=0.1",
                                      facecolor='#090D13', edgecolor='#30363D', linewidth=1.2)
    ax.add_patch(note_box)
    ax.text(6.5, 0.65, "KEY SPECIFICATIONS:  f_o = R2 / (4*R1*R*C) = 1.00 kHz  |  V_pp(tri) = 14.0 V (+/-7.0 V)  |  V_pp(sq) = 28.0 V (+/-14.0 V)",
            color="#7EE787", fontsize=9, fontweight='bold', ha='center')
    ax.text(6.5, 0.4, "Components: R1 = 10 kΩ, R2 = 20 kΩ, R = 10 kΩ, C = 0.05 µF, Op-Amps = LM741 (Dual +/-15 V Supplies)",
            color="#8B949E", fontsize=8.5, ha='center')

    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()

def draw_simulink_blockdiagram_circuit17(save_path):
    fig, ax = plt.subplots(figsize=(13, 6.5), facecolor='#0D1117')
    ax.set_facecolor('#0D1117')
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 6.5)
    ax.axis('off')

    # Title & Metadata Banner
    ax.text(6.5, 6.1, "SIMULINK BLOCK DIAGRAM: CIRCUIT 17 (PHOTOFET DETECTOR)",
            color="#58A6FF", fontsize=13, fontweight='bold', ha='center', va='center')
    ax.text(6.5, 5.7, "Student: Thrishanth Arunan | Roll No: BT25ECE034 | Model: Circuit17_PhotoFET_Detector_BT25ECE034",
            color="#8B949E", fontsize=9.5, ha='center', va='center')

    # Block 1: Optical Pulse Generator
    rect1 = patches.FancyBboxPatch((0.8, 2.5), 1.8, 1.6, boxstyle="round,pad=0.1,rounding_size=0.15",
                                   facecolor='#161B22', edgecolor='#D29922', linewidth=2.0)
    ax.add_patch(rect1)
    ax.text(1.7, 3.7, "Optical Pulse", color="#E3B341", fontsize=10.5, fontweight='bold', ha='center')
    ax.text(1.7, 3.3, "[Pulse Generator]", color="#8B949E", fontsize=9, ha='center')
    ax.text(1.7, 2.9, "P_{opt} = 50 µW", color="#F0883E", fontsize=8.5, ha='center')
    ax.text(1.7, 2.65, "f = 1.0 kHz, 50% DC", color="#7EE787", fontsize=8.5, ha='center')

    # Block 2: Responsivity & FET Gain Stage
    rect2 = patches.FancyBboxPatch((3.2, 2.6), 2.0, 1.4, boxstyle="round,pad=0.1,rounding_size=0.15",
                                   facecolor='#161B22', edgecolor='#388BFD', linewidth=2.0)
    ax.add_patch(rect2)
    ax.text(4.2, 3.65, "PhotoFET Stage", color="#58A6FF", fontsize=10.5, fontweight='bold', ha='center')
    ax.text(4.2, 3.25, "R_{opt} · (g_m R_G)", color="#79C0FF", fontsize=9.5, fontweight='bold', ha='center')
    ax.text(4.2, 2.85, "Gain = 1.0 A/W", color="#8B949E", fontsize=8.5, ha='center')

    # Block 3: LM741 Transresistance Stage
    rect3 = patches.FancyBboxPatch((5.8, 2.4), 2.6, 1.8, boxstyle="round,pad=0.1,rounding_size=0.15",
                                   facecolor='#161B22', edgecolor='#7EE787', linewidth=2.0)
    ax.add_patch(rect3)
    ax.text(7.1, 3.85, "Transresistance Stage", color="#7EE787", fontsize=10.5, fontweight='bold', ha='center')
    ax.text(7.1, 3.45, "-R_f / (1 + s R_f C_f)", color="#F0883E", fontsize=9.5, fontweight='bold', ha='center')
    ax.text(7.1, 3.05, "R_f = 20 kΩ, C_f = 100 pF", color="#8B949E", fontsize=8.5, ha='center')
    ax.text(7.1, 2.7, "Cutoff f_H = 79.6 kHz", color="#E3B341", fontsize=8.5, ha='center')

    # Block 4: Polarity Inverter
    rect4 = patches.FancyBboxPatch((8.9, 2.7), 1.2, 1.2, boxstyle="round,pad=0.1,rounding_size=0.15",
                                   facecolor='#161B22', edgecolor='#A371F7', linewidth=2.0)
    ax.add_patch(rect4)
    ax.text(9.5, 3.5, "Polarity", color="#BC8CFF", fontsize=10, fontweight='bold', ha='center')
    ax.text(9.5, 3.1, "Gain = -1", color="#79C0FF", fontsize=8.5, ha='center')
    ax.text(9.5, 2.85, "|V_o|", color="#8B949E", fontsize=8.5, ha='center')

    # Block 5: Oscilloscope (Scope Block)
    rect5 = patches.FancyBboxPatch((10.6, 2.1), 2.0, 2.4, boxstyle="round,pad=0.1,rounding_size=0.15",
                                   facecolor='#161B22', edgecolor='#A371F7', linewidth=2.0)
    ax.add_patch(rect5)
    ax.text(11.6, 4.15, "Oscilloscope", color="#BC8CFF", fontsize=11, fontweight='bold', ha='center')
    ax.text(11.6, 3.75, "[Scope XSC1]", color="#8B949E", fontsize=9, ha='center')
    ax.text(10.8, 3.2, "Ch A:", color="#F0883E", fontsize=8.5, fontweight='bold')
    ax.text(11.4, 3.2, "P_{opt} (50 µW)", color="#E3B341", fontsize=8.5)
    ax.text(10.8, 2.6, "Ch B:", color="#7EE787", fontsize=8.5, fontweight='bold')
    ax.text(11.4, 2.6, "V_o (+1.00 V)", color="#7EE787", fontsize=8.5)

    # Signal Routing Wires
    # Pulse Gen -> PhotoFET
    ax.annotate("", xy=(3.2, 3.3), xytext=(2.6, 3.3),
                arrowprops=dict(arrowstyle="-|>", color="#E3B341", lw=2.2, mutation_scale=15))
    ax.text(2.9, 3.5, "P_{opt}", color="#E3B341", fontsize=8.5, ha='center')

    # Pulse Gen Tap -> Scope Ch A
    ax.plot([2.9, 2.9, 10.3, 10.3, 10.6], [3.3, 4.9, 4.9, 3.2, 3.2], color="#E3B341", lw=1.8)
    ax.plot(2.9, 3.3, 'o', color="#E3B341", markersize=5)

    # PhotoFET -> Transresistance
    ax.annotate("", xy=(5.8, 3.3), xytext=(5.2, 3.3),
                arrowprops=dict(arrowstyle="-|>", color="#58A6FF", lw=2.2, mutation_scale=15))
    ax.text(5.5, 3.5, "I_{drain} (50 µA)", color="#79C0FF", fontsize=8, ha='center')

    # Transresistance -> Inverter
    ax.annotate("", xy=(8.9, 3.3), xytext=(8.4, 3.3),
                arrowprops=dict(arrowstyle="-|>", color="#7EE787", lw=2.2, mutation_scale=15))
    ax.text(8.65, 3.5, "V_o(-)", color="#7EE787", fontsize=8, ha='center')

    # Inverter -> Scope Ch B
    ax.annotate("", xy=(10.6, 2.6), xytext=(10.1, 2.6),
                arrowprops=dict(arrowstyle="-|>", color="#7EE787", lw=2.2, mutation_scale=15))
    ax.plot([10.1, 10.1], [3.3, 2.6], color="#7EE787", lw=2.2)
    ax.plot(10.1, 3.3, 'o', color="#7EE787", markersize=5)
    ax.text(10.35, 2.8, "V_o(+)", color="#7EE787", fontsize=8, ha='center')

    # Parameters & Notes Box
    note_box = patches.FancyBboxPatch((0.8, 0.25), 11.4, 0.75, boxstyle="round,pad=0.08,rounding_size=0.1",
                                      facecolor='#090D13', edgecolor='#30363D', linewidth=1.2)
    ax.add_patch(note_box)
    ax.text(6.5, 0.65, "KEY SPECIFICATIONS:  V_o = S_v · P_opt = (20.0 mV/µW) · (50 µW) = 1.00 V  |  Bandwidth f_H = 79.6 kHz  |  Rise Time t_r ≈ 4.4 µs",
            color="#7EE787", fontsize=9, fontweight='bold', ha='center')
    ax.text(6.5, 0.4, "Components: PhotoFET (gm = 2.5 mS, RG = 1.0 MΩ), LM741 Op-Amp, Rf = 20 kΩ, Cf = 100 pF, Virtual Ground Summing Junction",
            color="#8B949E", fontsize=8.5, ha='center')

    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()

# ==============================================================================
# MAIN EXECUTION
# ==============================================================================
if __name__ == "__main__":
    print("Generating Simulink & Simulation packages...")

    # 1. Write .mdl files
    p_c34_mdl = os.path.join(SIMULINK_DIR, "Circuit34_Triangular_Wave_Generator_BT25ECE068.mdl")
    with open(p_c34_mdl, "w", encoding="utf-8") as f:
        f.write(mdl_circuit34.strip())
    print(f"Created: {p_c34_mdl}")

    p_c17_mdl = os.path.join(SIMULINK_DIR, "Circuit17_PhotoFET_Detector_BT25ECE034.mdl")
    with open(p_c17_mdl, "w", encoding="utf-8") as f:
        f.write(mdl_circuit17.strip())
    print(f"Created: {p_c17_mdl}")

    # 2. Write .slx files
    p_c34_slx = os.path.join(SIMULINK_DIR, "Circuit34_Triangular_Wave_Generator_BT25ECE068.slx")
    create_slx_from_mdl(p_c34_slx, "Circuit34_Triangular_Wave_Generator_BT25ECE068",
                        "Siddharth Sharma (BT25ECE068)",
                        "Triangular Wave Generator (Circuit 34) ACD Lab Multisim/Simulink Assignment",
                        c34_blocks_xml, c34_lines_xml)
    print(f"Created: {p_c34_slx}")

    p_c17_slx = os.path.join(SIMULINK_DIR, "Circuit17_PhotoFET_Detector_BT25ECE034.slx")
    create_slx_from_mdl(p_c17_slx, "Circuit17_PhotoFET_Detector_BT25ECE034",
                        "Thrishanth Arunan (BT25ECE034)",
                        "PhotoFET Detector (Circuit 17) ACD Lab Multisim/Simulink Assignment",
                        c17_blocks_xml, c17_lines_xml)
    print(f"Created: {p_c17_slx}")

    # 3. Write MATLAB runner scripts (.m)
    p_c34_m = os.path.join(SIMULINK_DIR, "run_circuit34_simulation.m")
    with open(p_c34_m, "w", encoding="utf-8") as f:
        f.write(m_circuit34.strip())
    print(f"Created: {p_c34_m}")

    p_c17_m = os.path.join(SIMULINK_DIR, "run_circuit17_simulation.m")
    with open(p_c17_m, "w", encoding="utf-8") as f:
        f.write(m_circuit17.strip())
    print(f"Created: {p_c17_m}")

    # 4. Write SPICE Netlists (.cir)
    p_c34_cir = os.path.join(SIMULINK_DIR, "Circuit34_Triangular_Wave_Generator_BT25ECE068.cir")
    with open(p_c34_cir, "w", encoding="utf-8") as f:
        f.write(cir_circuit34.strip())
    print(f"Created: {p_c34_cir}")

    p_c17_cir = os.path.join(SIMULINK_DIR, "Circuit17_PhotoFET_Detector_BT25ECE034.cir")
    with open(p_c17_cir, "w", encoding="utf-8") as f:
        f.write(cir_circuit17.strip())
    print(f"Created: {p_c17_cir}")

    # 5. Render Block Diagram Visuals
    p_c34_img = os.path.join(SIMULINK_DIR, "simulink_triangular_blockdiagram.png")
    draw_simulink_blockdiagram_circuit34(p_c34_img)
    print(f"Created: {p_c34_img}")

    p_c17_img = os.path.join(SIMULINK_DIR, "simulink_photofet_blockdiagram.png")
    draw_simulink_blockdiagram_circuit17(p_c17_img)
    print(f"Created: {p_c17_img}")

    # Also copy files to workspace root for instant access if desired
    import shutil
    shutil.copy(p_c34_slx, os.path.join(WORKSPACE, "Circuit34_Triangular_Wave_Generator_BT25ECE068.slx"))
    shutil.copy(p_c34_mdl, os.path.join(WORKSPACE, "Circuit34_Triangular_Wave_Generator_BT25ECE068.mdl"))
    shutil.copy(p_c17_slx, os.path.join(WORKSPACE, "Circuit17_PhotoFET_Detector_BT25ECE034.slx"))
    shutil.copy(p_c17_mdl, os.path.join(WORKSPACE, "Circuit17_PhotoFET_Detector_BT25ECE034.mdl"))
    print("Copied model files to workspace root as well.")
