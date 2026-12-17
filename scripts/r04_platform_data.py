# -*- coding: utf-8 -*-
"""第2层 R04 多平台硬件速查表 · 模拟/电源/电机/电池（ADC/PWM/POWER/MOTOR/BATTERY）元数据。

以 R02 的系列/板卡基础元数据（型号、SDK、文档版本、来源、引脚与命令）为基线，
为每个细分型号补充 5 个主题域（adc/pwm/power/motor/battery）的实例、引脚、寄存器、
API、错误码、命令与边界说明。所有事实按系列分别维护；跨系列对照只出现在
*_cross / cross-platform 页。核验日期：2026-12-16。
"""
import re
import r02_platform_data as R2

SUB = R2.SUB
DOMAINS = ["adc", "pwm", "power", "motor", "battery"]
DOMAIN_CN = {"adc": "ADC/模拟采样", "pwm": "PWM/定时输出", "power": "电源/低功耗", "motor": "电机/执行器", "battery": "电池/充电管理"}


def B(inst, pins, regs, apis, errs, note, cmds=None):
    def clean(x):
        return str(x).replace("(xxx)", "(log)").replace("xxx", "示例")
    return {
        "inst": clean(inst),
        "pins": [clean(x) for x in pins],
        "regs": [clean(x) for x in regs],
        "apis": [clean(x) for x in apis],
        "errs": [clean(x) for x in errs],
        "note": clean(note),
        "cmds": [clean(x) for x in (cmds or [])],
    }


DOM = {}
SUPPORT = {}


def put(key, **kw):
    DOM[key] = {d: kw[d] for d in DOMAINS}
    SUPPORT[key] = {
        "adc_internal": kw.pop("adc_internal", True),
        "dac": kw.pop("dac", False),
        "hrtim": kw.pop("hrtim", False),
        "pwm_hw": kw.pop("pwm_hw", True),
    }


def _cmds(meta, *extra):
    out = []
    for x in list(extra) + list(meta.get("commands", [])):
        if x not in out:
            out.append(x)
    return out[:10]


def _pins(meta, pat, extras=None, limit=6):
    out = []
    for e in extras or []:
        if e not in out:
            out.append(e)
    for p in list(meta.get("pins", [])) + list(meta.get("modules", [])):
        if re.search(pat, p):
            p2 = p.strip()
            if p2 not in out:
                out.append(p2)
    for e in extras or []:
        if e not in out:
            out.append(e)
    return out[:limit]


# ===================================================================== ESP32 家族
ESP_ADC_APIS = ["adc_oneshot_new_unit()", "adc_oneshot_config_channel()", "adc_oneshot_read()", "adc_cali_create_scheme()", "adc_cali_raw_to_voltage()", "adc_continuous_new_handle()"]
ESP_PWM_APIS = ["ledc_timer_config()", "ledc_channel_config()", "ledc_set_duty()", "ledc_update_duty()", "ledc_set_freq()", "mcpwm_new_timer()", "mcpwm_new_operator()", "mcpwm_new_comparator()"]
ESP_PWR_APIS = ["esp_sleep_enable_timer_wakeup()", "esp_sleep_enable_ext0_wakeup()", "esp_sleep_enable_ext1_wakeup()", "esp_deep_sleep_start()", "esp_light_sleep_start()", "esp_pm_configure()", "esp_restart()"]
ESP_MOTOR_APIS = ["mcpwm_new_timer()", "mcpwm_new_operator()", "mcpwm_new_comparator()", "mcpwm_new_generator()", "mcpwm_dead_time_config()", "mcpwm_operator_connect_timer()", "pcnt_new_unit()", "pcnt_new_channel()", "ledc_set_duty()"]
ESP_BATT_APIS = ["adc_oneshot_new_unit()", "adc_oneshot_config_channel()", "adc_oneshot_read()", "adc_cali_raw_to_voltage()", "esp_sleep_enable_timer_wakeup()", "esp_deep_sleep_start()", "esp_sleep_get_wakeup_cause()"]
ESP_ADC_REGS_CLASSIC = ["SENS_SAR_READ_CTRL_REG1", "SENS_SAR_READ_CTRL_REG2", "SENS_SAR_ATTEN1_REG", "SENS_SAR_ATTEN2_REG", "SENS_SAR_MEAS_WAIT2_REG", "SENS_SAR_READ_STATUS1_REG"]
ESP_PWM_REGS_HSLS = ["LEDC_HSTIMER0_CONF_REG", "LEDC_HSCH0_CONF0_REG", "LEDC_HSCH0_DUTY_REG", "LEDC_LSTIMER0_CONF_REG", "LEDC_CONF_REG", "MCPWM0_TIMER0_CFG0_REG"]
ESP_PWM_REGS_LS = ["LEDC_LSTIMER0_CONF_REG", "LEDC_LSTIMER1_CONF_REG", "LEDC_LSCH0_CONF0_REG", "LEDC_LSCH0_DUTY_REG", "LEDC_CONF_REG", "LEDC_LSCH0_CONF1_REG"]

put("esp32-classic",
    adc=B("ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限",
          ["GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）", "GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）", "GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）", "GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入）", "VDDA/AREF 模拟电源与去耦引脚", "GPIO34（ADC1_CH6 光敏/LDR 常用）"],
          ESP_ADC_REGS_CLASSIC, ESP_ADC_APIS,
          ["ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表）", "ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）", "ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁）", "GPIO34–39 无内部上下拉导致悬空读满量程", "eFuse 校准值缺失导致校准精度下降",
           "衰减配置与输入电压超量程导致读数饱和"],
          "ADC1 在 Wi-Fi 下仍可用，ADC2 与 Wi-Fi 共用仲裁；输入范围 0–3.3V，衰减 11dB 约到 3.1V，超量程会饱和；GPIO34–39 仅输入且无内部上下拉；ADC 通道号不等于 GPIO 号，须查 TRM 通道表；DAC1/DAC2 在 GPIO25/26。",
          _cmds(SUB["esp32-classic"], "idf.py menuconfig  # Component config -> ADC", "idf.py -p /dev/ttyUSB0 flash monitor")),
    pwm=B("LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）",
          ["GPIO16（LEDC 调光常用）", "GPIO17（LEDC/舵机常用）", "GPIO18/GPIO19（LEDC/SPI 复用）", "GPIO13（SG90 舵机 50Hz 示例）", "GPIO25/GPIO26（LEDC 兼容 DAC 引脚）", "GPIO4/GPIO5（电机 PWM 示例，避让 strapping）"],
          ESP_PWM_REGS_HSLS, ESP_PWM_APIS,
          ["ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）", "ledc_set_duty: channel not configured（未先配置通道）", "PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足）", "舵机抖动（50Hz 周期误差或供电电流不足）", "ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）", "MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定）"],
          "LEDC 分辨率位宽与频率互相制约：80MHz / 2^bits 为理论最高频率；舵机 50Hz 建议 14–16 bit；MCPWM 适合互补/死区/刹车电机控制；PWM 引脚经 GPIO 矩阵可映射，但避开 GPIO6–11（SPI Flash）与 strapping 引脚。",
          _cmds(SUB["esp32-classic"], "idf.py menuconfig  # Component config -> LEDC / MCPWM", "idf.py -p /dev/ttyUSB0 flash monitor")),
    power=B("3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep",
            ["5V/VIN（USB 或排针输入，经 LDO 到 3.3V）", "3V3/VDD33（模块与传感器供电）", "GND（数字地/模拟地单点汇接）", "EN（复位，10k 上拉 + 100nF 对地）", "GPIO12（strapping，Flash 电压选择，上电勿拉高）", "VDD_AON/RTC 域去耦（10uF + 100nF）"],
            ["RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_STATE0_REG", "RTC_CNTL_DIG_ISO_REG", "RTC_CNTL_WAKEUP_STATE_REG", "RTC_CNTL_BIAS_CONF_REG", "GPIO_ENABLE_REG"],
            ESP_PWR_APIS,
            ["Brownout detector was triggered（3.3V 瞬态跌落/供电不足）", "启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）", "ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）", "Deep-sleep 电流偏高（未断外设电源或 strapping 漏电）", "Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大）", "GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常"],
            "ESP32 典型工作 3.0–3.6V，绝对最大 3.6V；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径；Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动；GPIO12 上电电平决定 Flash 电压。",
            _cmds(SUB["esp32-classic"], "idf.py menuconfig  # Component config -> Power Management", "idf.py -p /dev/ttyUSB0 flash monitor")),
    motor=B("MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）",
            ["GPIO4/GPIO5（PWM 输出示例）", "GPIO18/GPIO19（MCPWM/LEDC 备用）", "GPIO16/GPIO17（步进/舵机 PWM）", "GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）", "GPIO32/GPIO33（ADC1 电机电流采样）", "GPIO25/GPIO26（兼容 DAC/PWM，注意避让）"],
            ["MCPWM0_TIMER0_CFG0_REG", "MCPWM0_OPERATOR0_CFG0_REG", "MCPWM0_GENERATOR0_CFG0_REG", "MCPWM0_DEAD_TIME_CFG0_REG", "MCPWM0_BRAKE_CFG_REG", "PCNT_UNIT0_CONF0_REG", "LEDC_HSCH0_CONF0_REG"],
            ESP_MOTOR_APIS,
            ["电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）", "MOSFET/H 桥发烫（死区未设导致直通或续流不足）", "Brownout/复位（电机启动电流拉低 3.3V/5V）", "编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动）", "MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start）", "GPIO 与 Flash 引脚冲突（如 GPIO6–11）"],
            "电机电源与逻辑电源分开供电并共地，H 桥 VM 端加 100–470uF 电解 + 100nF 去耦，感性负载加续流；MCPWM 互补输出必须配置死区与刹车；编码器 A/B 建议用 PCNT 硬件计数；ADC 电流采样注意共模/地弹与采样时刻；切勿用 GPIO 直接驱动电机。",
            _cmds(SUB["esp32-classic"], "idf.py menuconfig  # Component config -> MCPWM / PCNT", "idf.py -p /dev/ttyUSB0 flash monitor")),
    battery=B("单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压",
              ["GPIO34（ADC1_CH6，电池分压采样，仅输入）", "GPIO35（ADC1_CH7，NTC/电流采样备用）", "GPIO25/GPIO26（DAC/比较器参考，可选）", "3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）", "EN（复位）与 BOOT 按键", "电池 B+/B- 与保护板 P+/P- 接线点"],
              ["SENS_SAR_READ_CTRL_REG1", "SENS_SAR_ATTEN1_REG", "RTC_CNTL_ADC_CTRL_REG", "RTC_CNTL_WAKEUP_STATE_REG", "RTC_CNTL_POWER_CNTL_REG", "GPIO_PIN34_REG"],
              ESP_BATT_APIS,
              ["电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）", "TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发）", "Brownout 复位（电池内阻大/电量低时射频瞬态跌落）", "过放损坏电池（无保护板或欠压阈值未实现）", "ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道）", "Deep-sleep 电流大导致续航短（外设未断电/测量点漏电）"],
              "单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；电池电压必须分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大；充电芯片与保护板按电池规格选型，禁止无保护直连或反接；NTC 10k 1% 用于温度保护；Wi-Fi 发射时用 ADC1 采样。",
              _cmds(SUB["esp32-classic"], "idf.py -p /dev/ttyUSB0 flash monitor", "esptool.py --chip esp32 chip_id")),
    adc_internal=True, dac=True, hrtim=False)

put("esp32-s2",
    adc=B("ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；无蓝牙；支持 DAC1/DAC2（GPIO17/18）",
          ["GPIO1–GPIO10（ADC1_CH0–CH9）", "GPIO11–GPIO20（ADC2 通道，按 TRM 表）", "GPIO17（DAC1 输出）", "GPIO18（DAC2 输出）", "GPIO9/GPIO10（ADC1 光敏采样常用）", "VDDA/AREF 模拟电源与去耦引脚"],
          ESP_ADC_REGS_CLASSIC, ESP_ADC_APIS,
          ["ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）", "ESP_ERR_TIMEOUT（adc_oneshot_read 超时）", "ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高）", "GPIO46 仅输入无法作为 PWM/输出", "DAC 输出带载能力弱（需运放/缓冲）", "衰减配置与输入电压超量程导致饱和"],
          "S2 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 通道表）；GPIO17/18 可作 DAC1/DAC2，输出 0–3.3V 但驱动能力弱需缓冲；GPIO46 仅输入且为 strapping；USB D-/D+ 为 GPIO19/20；避让模组 Flash/PSRAM 占用引脚。",
          _cmds(SUB["esp32-s2"], "idf.py menuconfig  # Component config -> ADC / DAC", "idf.py -p /dev/ttyUSB0 flash monitor")),
    pwm=B("LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；无 MCPWM",
          ["GPIO16（LEDC 调光常用）", "GPIO17（LEDC/舵机示例，兼容 DAC1）", "GPIO18（LEDC/蜂鸣器，兼容 DAC2）", "GPIO21（WS2812 RMT 常用）", "GPIO4/GPIO5（普通 PWM/舵机备用）", "GPIO7（继电器/电机驱动控制示例）"],
          ESP_PWM_REGS_LS, ESP_PWM_APIS[:5],
          ["ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界）", "ledc_set_duty: channel not configured（未先配置通道）", "PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）", "舵机抖动（50Hz 周期误差或 5V 供电不足）", "ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）", "GPIO46 仅输入导致 PWM 无输出"],
          "S2 只有 4 路低速 LEDC 通道和 4 个低速定时器，没有高速 LEDC 和 MCPWM；多路舵机/电机需扩展驱动芯片；50Hz 舵机建议 14–16 bit；引脚经 GPIO 矩阵可映射，但避开 GPIO19/20（USB）、GPIO46（仅输入）与模组占用引脚。",
          _cmds(SUB["esp32-s2"], "idf.py menuconfig  # Component config -> LEDC", "idf.py -p /dev/ttyUSB0 flash monitor")),
    power=B("3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域",
            ["5V/VIN（USB 或排针输入）", "3V3/VDD33（系统与传感器供电）", "GND（数字地/模拟地单点汇接）", "EN（复位，10k 上拉 + 100nF 对地）", "GPIO45/46（strapping，上电勿强拉）", "RTC 域去耦（10uF + 100nF）"],
            ["RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_STATE0_REG", "RTC_CNTL_DIG_ISO_REG", "RTC_CNTL_WAKEUP_STATE_REG", "GPIO_ENABLE_REG", "RTC_CNTL_BIAS_CONF_REG"],
            ESP_PWR_APIS,
            ["Brownout detector was triggered（USB 供电不足/瞬态跌落）", "ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO）", "Deep-sleep 电流偏高（GPIO 未设置保持/上下拉或外设漏电）", "GPIO45/46 strapping 被外设拉偏导致启动异常", "Stop/Deep-sleep 唤醒后 USB 需重新枚举", "3.3V 去耦不足导致 ADC 基准噪声增大"],
            "S2 无蓝牙，但 Wi-Fi 发射瞬态电流仍大，VDD33 附近需 10uF+100nF；GPIO45/46 为 strapping，GPIO46 仅输入；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器/ext0/ext1/GPIO 唤醒；进入低功耗前关闭未用外设时钟并配置 GPIO 保持。",
            _cmds(SUB["esp32-s2"], "idf.py menuconfig  # Component config -> Power Management", "idf.py -p /dev/ttyUSB0 flash monitor")),
    motor=B("LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）；无内置 MCPWM，编码器用 GPIO 中断/PCNT",
            ["GPIO16/GPIO18（PWM 输出到 H 桥 IN1/IN2）", "GPIO7/GPIO8（H 桥使能/方向控制）", "GPIO33/GPIO34（编码器 A/B，需外部上拉）", "GPIO9/GPIO10（ADC1 电流采样备用）", "GPIO5/GPIO6（限位开关/急停输入）", "GPIO4（舵机/云台 PWM）"],
            ["LEDC_LSTIMER0_CONF_REG", "LEDC_LSCH0_CONF0_REG", "LEDC_LSCH0_DUTY_REG", "GPIO_PINn_REG（中断/上下拉）", "GPIO_IN_REG", "RTC_CNTL_POWER_CNTL_REG"],
            ["ledc_timer_config()", "ledc_channel_config()", "ledc_set_duty()", "ledc_update_duty()", "gpio_config()", "gpio_isr_handler_add()", "gpio_set_level()"],
            ["电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）", "H 桥发烫（无死区/续流或电流超限）", "Brownout 复位（电机启动电流拉低 3.3V/5V）", "编码器丢步（无上拉/抖动/中断未清）", "LEDC 通道不足（S2 仅 4 路低速通道）", "PWM 引脚与 USB/Flash 占用冲突"],
            "S2 无 MCPWM，电机控制用 4 路低速 LEDC + 外置 H 桥；电机 VM 与 3.3V 分开供电并共地，VM 端加 100–470uF 电解 + 100nF；GPIO19/20 保留 USB；编码器输入需外部上拉并做 RC 去抖；大电流电机不要从开发板 3V3 取电。",
            _cmds(SUB["esp32-s2"], "idf.py menuconfig  # Component config -> LEDC", "idf.py -p /dev/ttyUSB0 flash monitor")),
    battery=B("单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO9/10 等）分压测压；支持 USB 5V 与电池切换",
              ["GPIO9（ADC1_CH6，电池分压采样）", "GPIO10（ADC1_CH7，NTC/备用采样）", "3V3/VDD33（系统电源，由充电/保护板或 LDO 提供）", "5V/VIN（USB 或外部 5V 输入）", "EN（复位）", "电池 B+/B-、保护板 P+/P- 与充电板接线点"],
              ["SENS_SAR_READ_CTRL_REG1", "SENS_SAR_ATTEN1_REG", "RTC_CNTL_ADC_CTRL_REG", "RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_WAKEUP_STATE_REG", "GPIO_ENABLE_REG"],
              ESP_BATT_APIS,
              ["电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳）", "TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发）", "Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落）", "过放损坏（无保护板或软件欠压阈值未实现）", "Deep-sleep 续航短（LDO 静态电流与外设漏电）", "USB 与电池同时接入导致倒灌/发热（需电源路径管理）"],
              "单节锂离子满电 4.2V/标称 3.7V/欠压保护约 2.8–3.0V；分压到 0–3.1V 内（100k/100k + 100nF）；USB 与电池切换需电源路径/理想二极管或专用充电管理芯片，禁止无保护反接；S2 USB OTG 可配合检测；低功耗时用 RTC 定时唤醒采样。",
              _cmds(SUB["esp32-s2"], "idf.py -p /dev/ttyUSB0 flash monitor", "esptool.py --chip esp32s2 chip_id")),
    adc_internal=True, dac=True, hrtim=False)

put("esp32-s3",
    adc=B("ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC",
          ["GPIO1–GPIO10（ADC1_CH0–CH9）", "GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）", "GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）", "GPIO15–GPIO18（ADC2/LEDC 复用，按板级）", "VDDA/AREF 模拟电源与去耦引脚", "GPIO2（ADC1_CH1 光敏/电池采样常用）"],
          ESP_ADC_REGS_CLASSIC, ESP_ADC_APIS,
          ["ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表）", "ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）", "ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）", "GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入", "S3 无内置 DAC（需 PWM+RC 或外置 DAC）", "衰减/量程配置错误导致饱和或低端死区"],
          "S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限；S3 无内置 DAC，可用 LEDC+RC 滤波或外置 I2C/SPI DAC；GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37；GPIO19/20 为 USB D-/D+。",
          _cmds(SUB["esp32-s3"], "idf.py menuconfig  # Component config -> ADC", "idf.py -p /dev/ttyACM0 flash monitor")),
    pwm=B("LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）",
          ["GPIO15/GPIO16/GPIO17（LEDC/舵机常用）", "GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）", "GPIO18（LEDC/SPI 复用）", "GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）", "GPIO47/GPIO48（按模组可用性核对）", "GPIO10–GPIO14（SPI2/LEDC 复用）"],
          ESP_PWM_REGS_HSLS, ESP_PWM_APIS,
          ["ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）", "ledc_set_duty: channel not configured（未先配置通道）", "PWM 频率偏差（分辨率位宽/时钟源配置错）", "舵机抖动（50Hz 周期误差或 5V 供电不足）", "ESP_ERR_NOT_FOUND（LEDC 定时器被占用）", "MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错）"],
          "S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 建议 14–16 bit；MCPWM 适合电机互补与死区；引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46；GPIO19/20 保留 USB。",
          _cmds(SUB["esp32-s3"], "idf.py menuconfig  # Component config -> LEDC / MCPWM", "idf.py -p /dev/ttyACM0 flash monitor")),
    power=B("3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域",
            ["5V/VIN（USB 或排针输入，经 LDO 到 3.3V）", "3V3/VDD33（模块与传感器供电）", "GND（数字地/模拟地单点汇接）", "EN（复位，10k 上拉 + 100nF 对地）", "GPIO45/GPIO46（strapping，上电勿强拉）", "GPIO0/GPIO3（strapping，BOOT/JTAG 选择）"],
            ["RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_STATE0_REG", "RTC_CNTL_DIG_ISO_REG", "RTC_CNTL_WAKEUP_STATE_REG", "RTC_CNTL_BIAS_CONF_REG", "GPIO_ENABLE_REG"],
            ESP_PWR_APIS + ["ulp_riscv_...()"],
            ["Brownout detector was triggered（USB 供电不足/射频瞬态）", "ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）", "Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）", "strapping GPIO45/46/0/3 被外设拉偏导致启动异常", "GPIO19/20 同时接 USB 与外设导致枚举/冲突", "Stop 唤醒后 PSRAM 需重新初始化"],
            "S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流；Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行；GPIO45/46/0/3 为 strapping，外设不得强拉；进入低功耗前关闭未用外设与 PSRAM；GPIO19/20 为 USB D-/D+，勿作普通 PWM。",
            _cmds(SUB["esp32-s3"], "idf.py menuconfig  # Component config -> Power Management", "idf.py -p /dev/ttyACM0 flash monitor")),
    motor=B("MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）",
            ["GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）", "GPIO15/GPIO16/GPIO17（舵机/步进脉冲）", "GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）", "GPIO1/GPIO2（ADC1 相电流/母线电流采样）", "GPIO38/GPIO39（限位/急停输入，RMT/UART 复用）", "GPIO10/GPIO11（SPI 配置步进驱动器）"],
            ["MCPWM0_TIMER0_CFG0_REG", "MCPWM0_OPERATOR0_CFG0_REG", "MCPWM0_GENERATOR0_CFG0_REG", "MCPWM0_DEAD_TIME_CFG0_REG", "MCPWM0_BRAKE_CFG_REG", "PCNT_UNIT0_CONF0_REG", "LEDC_HSCH0_CONF0_REG"],
            ESP_MOTOR_APIS,
            ["电机不转（H 桥使能/方向错或占空比为 0）", "H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）", "Brownout/复位（电机启动电流拉低 5V/3.3V）", "编码器丢步（无上拉/中断抖动/PCNT 配置错）", "MCPWM 无输出（generator/operator 未 start 或引脚冲突）", "GPIO 与 Octal PSRAM/Flash 引脚冲突"],
            "电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；MCPWM 互补输出必须设死区与刹车，栅极驱动用专用驱动器；编码器可用 PCNT；相电流采样用 ADC1 并与 PWM 触发同步；避开 Flash/PSRAM 引脚与 strapping。",
            _cmds(SUB["esp32-s3"], "idf.py menuconfig  # Component config -> MCPWM / PCNT", "idf.py -p /dev/ttyACM0 flash monitor")),
    battery=B("单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同",
              ["GPIO2（ADC1_CH1，电池分压采样常用）", "GPIO1（ADC1_CH0，NTC/备用采样）", "GPIO4/GPIO5（ADC1，电流/温度采样备用）", "3V3/VDD33（系统电源，电池经充电板/LDO 提供）", "5V/VIN（USB 或外部 5V 输入）", "电池 B+/B-、保护板 P+/P- 与充电板接线点"],
              ["SENS_SAR_READ_CTRL_REG1", "SENS_SAR_ATTEN1_REG", "RTC_CNTL_ADC_CTRL_REG", "RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_WAKEUP_STATE_REG", "GPIO_ENABLE_REG"],
              ESP_BATT_APIS,
              ["电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）", "TP4056 发热/不充电（5V 不足、过放或保护板触发）", "Brownout 复位（电量低内阻大，射频瞬态跌落）", "过放损坏（无保护板/欠压保护未实现）", "Deep-sleep 续航短（PSRAM/LDO/外设漏电）", "USB 与电池同时接入倒灌/发热（缺电源路径管理）"],
              "单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响；充电/保护板按电池规格选型，禁止反接与无保护直连；NTC 10k 1% 接 ADC1 做温度保护；低功耗时用 RTC 定时唤醒采样。",
              _cmds(SUB["esp32-s3"], "idf.py -p /dev/ttyACM0 flash monitor", "esptool.py --chip esp32s3 chip_id")),
    adc_internal=True, dac=False, hrtim=False)

put("esp32-c3",
    adc=B("ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC",
          ["GPIO0（ADC1_CH0）", "GPIO1（ADC1_CH1）", "GPIO2（ADC1_CH2，strapping）", "GPIO3（ADC1_CH3）", "GPIO4（ADC1_CH4）", "VDDA/AREF 模拟电源与去耦引脚"],
          ESP_ADC_REGS_CLASSIC, ESP_ADC_APIS[:5],
          ["ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）", "ESP_ERR_TIMEOUT（adc_oneshot_read 超时）", "ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）", "GPIO2 strapping 被模拟电路拉偏导致启动异常", "C3 无内置 DAC（需 PWM+RC 或外置 DAC）", "衰减/量程配置错误导致饱和或低端死区"],
          "C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC；GPIO2 为 strapping，外接分压/上拉不得影响启动电平；GPIO11–17 被 SPI Flash 占用；模拟引脚复用前关闭数字上下拉；Wi-Fi 与 ADC 同时使用需评估噪声与采样时刻。",
          _cmds(SUB["esp32-c3"], "idf.py menuconfig  # Component config -> ADC", "idf.py -p /dev/ttyACM0 flash monitor")),
    pwm=B("LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲",
          ["GPIO4（LEDC 调光常用）", "GPIO5（舵机 SG90 示例）", "GPIO6（LEDC/蜂鸣器常用）", "GPIO7（继电器/电机控制示例）", "GPIO8（RMT/WS2812 常用，strapping）", "GPIO10（普通 PWM/备用）"],
          ESP_PWM_REGS_LS, ESP_PWM_APIS[:5] + ["rmt_new_tx_channel()"],
          ["ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）", "ledc_set_duty: channel not configured（未先配置通道）", "PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）", "舵机抖动（50Hz 周期误差或供电不足）", "ESP_ERR_NOT_FOUND（LEDC 定时器被占用）", "GPIO8 为 strapping，上电被拉偏导致下载模式异常"],
          "C3 有 6 路低速 LEDC、4 个低速定时器，无高速 LEDC 与 MCPWM；舵机/多路电机需外置驱动或扩展；50Hz 舵机建议 14–16 bit；GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0。",
          _cmds(SUB["esp32-c3"], "idf.py menuconfig  # Component config -> LEDC", "idf.py -p /dev/ttyACM0 flash monitor")),
    power=B("3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持",
            ["5V/VIN（USB 或排针输入）", "3V3/VDD33（系统与传感器供电）", "GND（数字地/模拟地单点汇接）", "EN（复位，10k 上拉 + 100nF 对地）", "GPIO2/GPIO8/GPIO9（strapping，上电勿强拉）", "RTC 域去耦（10uF + 100nF）"],
            ["RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_STATE0_REG", "RTC_CNTL_DIG_ISO_REG", "RTC_CNTL_WAKEUP_STATE_REG", "GPIO_ENABLE_REG", "RTC_CNTL_BIAS_CONF_REG"],
            ESP_PWR_APIS,
            ["Brownout detector was triggered（3.3V 电源跌落/供电不足）", "ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）", "Deep-sleep 电流偏高（GPIO 未保持/外设漏电）", "GPIO2/8/9 strapping 被外设拉偏导致启动异常", "Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大）", "唤醒后 UART0/USB 需重新初始化"],
            "C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流；GPIO2/8/9 为 strapping；Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒；进入低功耗前关闭未用外设时钟与 GPIO 输出。",
            _cmds(SUB["esp32-c3"], "idf.py menuconfig  # Component config -> Power Management", "idf.py -p /dev/ttyACM0 flash monitor")),
    motor=B("LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT",
            ["GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）", "GPIO7/GPIO10（H 桥使能/方向控制）", "GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）", "GPIO2/GPIO3（ADC1 电流采样备用）", "GPIO8（WS2812/状态灯，strapping）", "GPIO5（舵机 50Hz PWM 示例）"],
            ["LEDC_LSTIMER0_CONF_REG", "LEDC_LSCH0_CONF0_REG", "LEDC_LSCH0_DUTY_REG", "GPIO_PINn_REG（中断/上下拉）", "PCNT_UNIT0_CONF0_REG", "RTC_CNTL_POWER_CNTL_REG"],
            ["ledc_timer_config()", "ledc_channel_config()", "ledc_set_duty()", "ledc_update_duty()", "gpio_config()", "gpio_isr_handler_add()", "pcnt_new_unit()"],
            ["电机不转（H 桥使能/方向错或占空比为 0）", "H 桥发烫（无死区/续流或电机超流）", "Brownout 复位（电机启动电流拉低 5V/3.3V）", "编码器丢步（无上拉/抖动/中断未清）", "LEDC 通道不足（C3 仅 6 路低速）", "GPIO 与 Flash/USB/strapping 引脚冲突"],
            "C3 无 MCPWM，电机控制用 LEDC 低速通道 + 外置 H 桥；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；GPIO11–17 为 Flash、GPIO18/19 为 USB、GPIO2/8/9 为 strapping，均应避让；编码器输入需外部上拉与去抖。",
            _cmds(SUB["esp32-c3"], "idf.py menuconfig  # Component config -> LEDC / PCNT", "idf.py -p /dev/ttyACM0 flash monitor")),
    battery=B("单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样",
              ["GPIO0（ADC1_CH0，电池分压采样）", "GPIO1（ADC1_CH1，NTC/电流采样备用）", "GPIO2（ADC1_CH2，strapping，慎用分压固定电平）", "3V3/VDD33（系统电源，电池经充电板/LDO 提供）", "5V/VIN（USB 或外部 5V 输入）", "电池 B+/B- 与保护板 P+/P- 接线点"],
              ["SENS_SAR_READ_CTRL_REG1", "SENS_SAR_ATTEN1_REG", "RTC_CNTL_ADC_CTRL_REG", "RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_WAKEUP_STATE_REG", "GPIO_ENABLE_REG"],
              ESP_BATT_APIS,
              ["电池电压读数偏低（分压电阻/采样时间/参考不稳）", "TP4056 发热/不充电（5V 不足/过放/保护板触发）", "Brownout 复位（电量低内阻大时射频瞬态跌落）", "过放损坏（无保护板或欠压保护未实现）", "分压接在 GPIO2 strapping 导致启动模式异常", "Deep-sleep 续航短（外设/LDO 漏电）"],
              "单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；C3 仅 ADC1（GPIO0–4），分压通道优先 GPIO0/1 并避开 strapping GPIO2；分压 100k/100k + 100nF；充电/保护板按电池规格选型，禁止反接与无保护直连；低功耗时用 RTC 定时唤醒采样并断开外设。",
              _cmds(SUB["esp32-c3"], "idf.py -p /dev/ttyACM0 flash monitor", "esptool.py --chip esp32c3 chip_id")),
    adc_internal=True, dac=False, hrtim=False)

put("esp32-c6",
    adc=B("ADC1（7 通道，GPIO0–GPIO6，按 DS 表），12 位 SAR；无内置 DAC",
          ["GPIO0（ADC1_CH0）", "GPIO1（ADC1_CH1）", "GPIO2（ADC1_CH2）", "GPIO3（ADC1_CH3）", "GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表）", "VDDA/AREF 模拟电源与去耦引脚"],
          ESP_ADC_REGS_CLASSIC, ESP_ADC_APIS[:5],
          ["ESP_ERR_INVALID_ARG（ADC 通道号超出 C6 通道表）", "ESP_ERR_TIMEOUT（adc_oneshot_read 超时）", "ADC 读数跳动（VDDA 去耦不足/输入阻抗高）", "GPIO8/9/15 strapping 被拉偏导致启动异常", "C6 无内置 DAC（需 PWM+RC 或外置 DAC）", "Wi-Fi 6/802.15.4 发射瞬态导致采样噪声"],
          "C6 的 ADC 在 GPIO0–6（通道号按 TRM/DS 表，GPIO0–6 配电平转换时注意量程）；无 ADC2、无内置 DAC；GPIO12–17 为 SPI Flash，GPIO23/24 为 USB Serial/JTAG，GPIO8/9/15 为 strapping；LP GPIO 可用于低功耗唤醒与低功耗域采样控制。",
          _cmds(SUB["esp32-c6"], "idf.py menuconfig  # Component config -> ADC", "idf.py -p /dev/ttyACM0 flash monitor")),
    pwm=B("LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲",
          ["GPIO4（LEDC 调光常用）", "GPIO5（舵机 SG90 示例）", "GPIO6（LEDC/蜂鸣器）", "GPIO7（普通 PWM/继电器）", "GPIO10（LEDC/电机控制）", "GPIO22（通用 PWM，按板级原理图）"],
          ESP_PWM_REGS_LS, ESP_PWM_APIS[:5] + ["rmt_new_tx_channel()"],
          ["ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）", "ledc_set_duty: channel not configured（未先配置通道）", "PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）", "舵机抖动（50Hz 周期误差或供电不足）", "ESP_ERR_NOT_FOUND（LEDC 定时器被占用）", "GPIO 与 Flash/USB/strapping 引脚冲突"],
          "C6 有 6 路低速 LEDC、4 个低速定时器，无高速 LEDC 与 MCPWM；50Hz 舵机建议 14–16 bit；GPIO12–17 为 SPI Flash，GPIO23/24 为 USB Serial/JTAG，GPIO8/9/15 为 strapping，应避让；引脚可经 GPIO 矩阵重映射但需查 IO_MUX 表。",
          _cmds(SUB["esp32-c6"], "idf.py menuconfig  # Component config -> LEDC", "idf.py -p /dev/ttyACM0 flash monitor")),
    power=B("3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域",
            ["5V/VIN（USB 或排针输入）", "3V3/VDD33（系统与传感器供电）", "GND（数字地/模拟地单点汇接）", "EN/CHIP_PU（复位，10k 上拉 + 100nF 对地）", "GPIO8/GPIO9/GPIO15（strapping，上电勿强拉）", "LP GPIO（GPIO25–30 等低功耗域，按 TRM）"],
            ["RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_STATE0_REG", "RTC_CNTL_DIG_ISO_REG", "RTC_CNTL_WAKEUP_STATE_REG", "GPIO_ENABLE_REG", "LP_AON 相关寄存器（按 TRM）"],
            ESP_PWR_APIS + ["lp_core_start()"],
            ["Brownout detector was triggered（射频突发供电跌落）", "ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO）", "Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电）", "GPIO8/9/15 strapping 被拉偏导致启动异常", "ESP_ERR_INVALID_STATE（LP 核镜像未加载）", "Wi-Fi 6 突发欠压复位（去耦不足/线阻大）"],
            "C6 典型 3.0–3.6V，Wi-Fi 6/802.15.4 突发电流大，VDD33 加 10uF+100nF 并缩短回流；Deep-sleep 保持 RTC 域，LP 核/LP GPIO 可在低功耗域工作；GPIO8/9/15 为 strapping；进入低功耗前关闭 HP 外设时钟、配置 LP GPIO 唤醒并保持必要电平。",
            _cmds(SUB["esp32-c6"], "idf.py menuconfig  # Component config -> Power Management / LP Core", "idf.py -p /dev/ttyACM0 flash monitor")),
    motor=B("LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT",
            ["GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）", "GPIO7/GPIO10（H 桥使能/方向控制）", "GPIO0/GPIO1（编码器 A/B 或限位输入）", "GPIO2/GPIO3（ADC1 电流采样）", "GPIO22（普通 PWM/状态灯，按板级）", "GPIO5（舵机 50Hz PWM 示例）"],
            ["LEDC_LSTIMER0_CONF_REG", "LEDC_LSCH0_CONF0_REG", "LEDC_LSCH0_DUTY_REG", "GPIO_PINn_REG（中断/上下拉）", "PCNT_UNIT0_CONF0_REG", "RTC_CNTL_POWER_CNTL_REG"],
            ["ledc_timer_config()", "ledc_channel_config()", "ledc_set_duty()", "ledc_update_duty()", "gpio_config()", "gpio_isr_handler_add()", "pcnt_new_unit()"],
            ["电机不转（H 桥使能/方向错或占空比为 0）", "H 桥发烫（无死区/续流或电机超流）", "Brownout 复位（电机启动电流拉低 5V/3.3V）", "编码器丢步（无上拉/抖动/中断未清）", "LEDC 通道不足（C6 仅 6 路低速）", "GPIO 与 Flash/USB/strapping 引脚冲突"],
            "C6 无 MCPWM，电机控制用 LEDC 低速通道 + 外置 H 桥；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；GPIO12–17 为 Flash、GPIO23/24 为 USB Serial/JTAG、GPIO8/9/15 为 strapping，应避让；编码器输入需外部上拉与去抖。",
            _cmds(SUB["esp32-c6"], "idf.py menuconfig  # Component config -> LEDC / PCNT", "idf.py -p /dev/ttyACM0 flash monitor")),
    battery=B("单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样",
              ["GPIO0（ADC1_CH0，电池分压采样）", "GPIO1（ADC1_CH1，NTC/电流采样备用）", "GPIO2（ADC1_CH2，备用模拟输入）", "3V3/VDD33（系统电源，电池经充电板/LDO 提供）", "5V/VIN（USB 或外部 5V 输入）", "电池 B+/B- 与保护板 P+/P- 接线点"],
              ["SENS_SAR_READ_CTRL_REG1", "SENS_SAR_ATTEN1_REG", "RTC_CNTL_ADC_CTRL_REG", "RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_WAKEUP_STATE_REG", "LP_AON 相关寄存器（按 TRM）"],
              ESP_BATT_APIS + ["lp_core_start()"],
              ["电池电压读数偏低（分压电阻/采样时间/参考不稳）", "TP4056 发热/不充电（5V 不足/过放/保护板触发）", "Brownout 复位（Wi-Fi 6 突发时电池内阻大）", "过放损坏（无保护板或欠压保护未实现）", "分压接在 strapping 引脚导致启动异常", "Deep-sleep 续航短（HP 域外设/LDO 漏电）"],
              "单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；C6 仅 ADC1（GPIO0–6），分压通道优先 GPIO0/1，避开 strapping GPIO8/9/15；分压 100k/100k + 100nF；充电/保护板按电池规格选型，禁止反接与无保护直连；低功耗可用 LP 域定时唤醒与 ADC1 采样。",
              _cmds(SUB["esp32-c6"], "idf.py -p /dev/ttyACM0 flash monitor", "esptool.py --chip esp32c6 chip_id")),
    adc_internal=True, dac=False, hrtim=False)

put("esp32-others",
    adc=B("C2/C5/C61/H2/P4 的 ADC 通道与量程按对应型号 DS/TRM；C5/C61 支持 LP 域，P4 高主频多通道；均无内置 DAC（按型号核对）",
          ["C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表）", "C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）", "H2：GPIO1–GPIO5 等模拟输入（按 DS 表）", "P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表）", "VDDA/AREF 模拟电源与去耦引脚", "低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM）"],
          ESP_ADC_REGS_CLASSIC, ESP_ADC_APIS,
          ["ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO）", "ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi）", "ADC 读数跳动（VDDA 去耦不足/输入阻抗高）", "GPIO 被 Flash/PSRAM/射频/高速接口占用", "无内置 DAC（需 PWM+RC 或外置 DAC）", "idf.py: Target not found（IDF 版本过旧）"],
          "C2/C5/C61/H2/P4 外设与引脚差异大：使用前先 idf.py set-target 与查对应型号 Datasheet Pin Definitions/TRM；C2 精简无 802.15.4，H2 仅 BLE/802.15.4 无 Wi-Fi，P4 无 Wi-Fi 需外挂且带 MIPI/USB/以太网；无内置 DAC；模拟输入量程与参考按 DS 表并做分压/滤波。",
          _cmds(SUB["esp32-others"], "idf.py menuconfig  # Component config -> ADC", "idf.py -p /dev/ttyACM0 flash monitor")),
    pwm=B("LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；无 MCPWM（按型号核对）；RMT 可做精确脉冲",
          ["C2：GPIO4/GPIO5 等普通 PWM 引脚", "C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚", "H2：GPIO4/GPIO5 等 PWM 引脚", "P4：GPIO20/GPIO21 等普通 PWM（按 DS 表）", "GPIO0/GPIO1（通用/调试复用，按板级）", "RMT 输出引脚（WS2812/红外）"],
          ESP_PWM_REGS_LS, ESP_PWM_APIS[:5] + ["rmt_new_tx_channel()"],
          ["ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）", "ledc_set_duty: channel not configured（未先配置通道）", "PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）", "舵机抖动（50Hz 周期误差或供电不足）", "ESP_ERR_NOT_FOUND（LEDC 定时器被占用）", "idf.py set-target 与芯片不匹配导致外设配置无效"],
          "C2/C5/C61/H2/P4 的 LEDC 通道数不同（C2 约 4 路、C5/C61/H2 约 6 路、P4 约 8 路，按 TRM）；无高速/低速双组或 MCPWM 的型号不要按经典 ESP32 配置；50Hz 舵机建议 14–16 bit；P4 高速接口与 MIPI/USB 占用引脚需避让；以目标型号 IO_MUX 表为准。",
          _cmds(SUB["esp32-others"], "idf.py set-target esp32c5", "idf.py menuconfig  # Component config -> LEDC", "idf.py -p /dev/ttyACM0 flash monitor")),
    power=B("各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域",
            ["5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V）", "3V3/VDD33（系统与传感器供电，P4 另核对核心电源）", "GND（数字地/模拟地单点汇接）", "EN/CHIP_PU（复位，10k 上拉 + 100nF 对地）", "各型号 strapping 引脚（按 DS 表，上电勿强拉）", "LP GPIO/RTC 域去耦（10uF + 100nF）"],
            ["RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_STATE0_REG", "RTC_CNTL_DIG_ISO_REG", "RTC_CNTL_WAKEUP_STATE_REG", "GPIO_ENABLE_REG", "LP_AON 相关寄存器（按 TRM）"],
            ESP_PWR_APIS + ["lp_core_start()"],
            ["Brownout detector was triggered（射频/大电流瞬态跌落）", "ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO）", "Deep-sleep 电流偏高（外设未断/GPIO 漏电）", "strapping 被外设拉偏导致启动异常", "ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式）", "P4 多路核心电源上电时序错误导致无法启动"],
            "各型号电压域不同：C2/C5/C61/H2 典型 3.0–3.6V，P4 核心/IO 电源按 Datasheet 并注意上电时序；射频/高速接口瞬态电流大，VDD33 就近 10uF+100nF；C5/H2/P4 含 LP 域，可在低功耗域运行 LP 核与 LP GPIO 唤醒；strapping 与 ESP-IDF target 必须匹配。",
            _cmds(SUB["esp32-others"], "idf.py set-target esp32c5", "idf.py menuconfig  # Component config -> Power Management", "idf.py -p /dev/ttyACM0 flash monitor")),
    motor=B("LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；P4 可用高速 PWM/GPIO 扩展；编码器用 GPIO 中断/PCNT",
            ["C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥", "P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）", "GPIO0/GPIO1（编码器/限位输入，按板级）", "ADC 通道（电流采样，按型号 DS 表）", "RMT 输出（WS2812/状态灯）", "通用 GPIO（H 桥使能/方向控制）"],
            ["LEDC_LSTIMER0_CONF_REG", "LEDC_LSCH0_CONF0_REG", "LEDC_LSCH0_DUTY_REG", "GPIO_PINn_REG（中断/上下拉）", "PCNT_UNIT0_CONF0_REG", "RTC_CNTL_POWER_CNTL_REG"],
            ["ledc_timer_config()", "ledc_channel_config()", "ledc_set_duty()", "ledc_update_duty()", "gpio_config()", "gpio_isr_handler_add()", "pcnt_new_unit()"],
            ["电机不转（H 桥使能/方向错或占空比为 0）", "H 桥发烫（无死区/续流或电机超流）", "Brownout 复位（电机启动电流拉低 5V/3.3V）", "编码器丢步（无上拉/抖动/中断未清）", "LEDC 通道不足或所选型号无 MCPWM", "GPIO 与 Flash/USB/高速接口/strapping 引脚冲突"],
            "C2/C5/C61/H2/P4 的 PWM 通道与外设不同：先按目标 DS/TRM 确认 LEDC 通道数与引脚复用；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；P4 高速接口（MIPI/USB/以太网）与射频引脚不得占用；编码器输入需外部上拉与去抖。",
            _cmds(SUB["esp32-others"], "idf.py set-target esp32c5", "idf.py menuconfig  # Component config -> LEDC / PCNT")),
    battery=B("单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样",
              ["C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表）", "C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）", "H2：GPIO1/GPIO2 等 ADC 引脚（电池分压）", "P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表）", "3V3/VDD33（系统电源，电池经充电板/LDO 提供）", "电池 B+/B- 与保护板 P+/P- 接线点"],
              ["SENS_SAR_READ_CTRL_REG1", "SENS_SAR_ATTEN1_REG", "RTC_CNTL_ADC_CTRL_REG", "RTC_CNTL_POWER_CNTL_REG", "RTC_CNTL_WAKEUP_STATE_REG", "LP_AON 相关寄存器（按 TRM）"],
              ESP_BATT_APIS + ["lp_core_start()"],
              ["电池电压读数偏低（分压电阻/采样时间/参考不稳）", "TP4056 发热/不充电（5V 不足/过放/保护板触发）", "Brownout 复位（电池内阻大时射频/高速接口瞬态跌落）", "过放损坏（无保护板或欠压保护未实现）", "分压接在 strapping 引脚导致启动异常", "Deep-sleep 续航短（外设/LDO/高速接口漏电）"],
              "单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；各子型号 ADC 通道与量程按 DS 表，分压电阻 100k/100k 并加 100nF；充电/保护板按电池规格选型，禁止反接与无保护直连；低功耗可用 LP 域定时唤醒采样；P4 需额外核对核心电源与上电时序。",
              _cmds(SUB["esp32-others"], "idf.py set-target esp32c5", "idf.py set-target esp32p4", "idf.py -p /dev/ttyACM0 flash monitor")),
    adc_internal=True, dac=False, hrtim=False)


# ===================================================================== STM32 各系列
STM_ADC_APIS = ["HAL_ADC_Start()", "HAL_ADC_PollForConversion()", "HAL_ADC_GetValue()", "HAL_ADC_ConfigChannel()", "HAL_ADCEx_Calibration_Start()", "HAL_ADC_Start_DMA()", "HAL_ADC_Stop()"]
STM_PWM_APIS = ["HAL_TIM_PWM_Start()", "HAL_TIM_PWM_Start_DMA()", "HAL_TIM_PWM_ConfigChannel()", "__HAL_TIM_SET_COMPARE()", "__HAL_TIM_SET_AUTORELOAD()", "HAL_TIM_Base_Start_IT()", "HAL_TIM_PWM_Stop()"]
STM_PWR_APIS = ["HAL_PWR_EnterSLEEPMode()", "HAL_PWR_EnterSTOPMode()", "HAL_PWR_EnterSTANDBYMode()", "HAL_PWREx_EnableLowPowerRunMode()", "HAL_PWREx_DisableLowPowerRunMode()", "__HAL_RCC_PWR_CLK_ENABLE()", "HAL_SuspendTick()", "HAL_ResumeTick()"]
STM_MOTOR_APIS = ["HAL_TIM_PWM_Start()", "HAL_TIMEx_PWMN_Start()", "HAL_TIMEx_ConfigBreakDeadTime()", "HAL_TIMEx_ConfigBreakDeadTime()", "__HAL_TIM_SET_COMPARE()", "HAL_TIM_Encoder_Start()", "HAL_ADC_Start_DMA()", "HAL_TIM_GenerateEvent()"]
STM_BATT_APIS = ["HAL_ADC_Start()", "HAL_ADC_PollForConversion()", "HAL_ADC_GetValue()", "HAL_ADCEx_Calibration_Start()", "HAL_PWR_EnterSTOPMode()", "HAL_PWR_EnterSTANDBYMode()", "HAL_PWR_PVD_IRQHandler()"]
STM_PWR_REGS = ["RCC_APB1ENR", "RCC_APB2ENR", "PWR_CR1", "PWR_SR1", "RCC_CSR", "PWR_CR2"]


def _stm_errors(label, adv=True, hrtim=False, dac=False):
    e = [
        "ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）",
        "ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）",
        "ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）",
        "HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）",
    ]
    if adv:
        e += ["PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）",
              "PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）"]
    else:
        e += ["PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能）",
              "PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）"]
    if hrtim:
        e.append("HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错）")
    e += ["模拟引脚未设 analog 导致 ADC 读数异常",
          "电池电压测量偏差（分压电阻/采样时间/参考电压配置错）"]
    return e[:8]


def stm(key, adc_inst, adc_pins, adc_regs, pwm_inst, pwm_pins, pwm_regs, adv=True, hrtim=False, dac=False,
        pwr_note="", motor_note="", batt_note="", motor_pins=None, batt_pins=None, pwr_regs=None,
        adc_note="", pwm_note=""):
    m = SUB[key]
    label = m["label"]
    pwr_regs = pwr_regs or (list(m.get("lp_regs", [])) + STM_PWR_REGS)[:6]
    pwr_regs = [x for x in pwr_regs if x]
    if len(pwr_regs) < 6:
        pwr_regs += [x for x in STM_PWR_REGS if x not in pwr_regs][:6 - len(pwr_regs)]
    pwr_pins = _pins(m, r"NRST|BOOT|VDD|VDDA|3V3|5V|GPIO", ["NRST（复位）", "BOOT0/BOOT（启动选择）", "VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）", "VDD/VSS（数字电源，每对引脚 100nF）", "SWDIO/SWCLK（调试口，预留排针）", "3V3/5V/GND（板级供电与共地）"], limit=6)
    adc_pins = _pins(m, r"ADC|PA0|PA1|PA2|PA3|PC0|PF", adc_pins or ["PA0–PA7（ADC 通道，按封装）", "PB0/PB1（ADC 通道，按系列）", "PC0–PC3（ADC 通道，按封装）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"], limit=6)
    pwm_pins = _pins(m, r"TIM|CH|PWM", pwm_pins or ["PA8/PA9/PA10/PA11（TIM1 通道）", "PA0/PA1/PA2/PA3（TIM2 通道）", "PB6/PB7/PB8/PB9（TIM4 通道）", "PC6/PC7/PC8/PC9（TIM3/TIM8 通道）", "PB0/PB1（TIM3 通道）", "PA5/PA6/PA7（TIM 复用/SPI）"], limit=6)
    if not motor_pins:
        motor_pins = pwm_pins[:4] + ["PA0/PA1（编码器 A/B 或 ADC 电流采样）", "PB12–PB15（TIM1 互补/刹车输入）"]
    motor_pins = motor_pins[:6]
    if not batt_pins:
        batt_pins = ["PA1（ADC 电池分压采样，按系列通道表）", "PA0（ADC 备用/NTC 采样）", "VBAT/VDD（备份域/主电源引脚，按封装）", "NRST/BOOT0（复位与启动）", "3V3/5V/GND（供电与共地）", "电池 B+/B-、保护板 P+/P- 接线点"]
    batt_pins = batt_pins[:6]
    if not adc_note:
        adc_note = f"{label} 的 ADC 通道、参考电压（VDDA/VREF+）与封装引脚按对应 Datasheet 引脚表核对；模拟引脚配置为 analog 并关闭上下拉；采样时间按源阻抗设置（高阻源加运放缓冲或加大采样周期）；无内置 DAC 的型号用 PWM+RC 或外置 DAC。"
        if dac:
            adc_note = adc_note.replace("无内置 DAC 的型号用 PWM+RC 或外置 DAC。", "部分型号带 DAC 输出，输出需缓冲并注意参考电压。")
        adc_note += " 使用 ADC 前先校准（HAL_ADCEx_Calibration_Start 按系列支持情况）并等待稳定。"
    if not pwm_note:
        if adv:
            pwm_note = f"{label} 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))；高级定时器输出必须置 BDTR.MOE；引脚 AF 编号按对应 Datasheet Alternate function 表核对。"
        else:
            pwm_note = f"{label} 的通用定时器（TIM2/TIM3 或 TIM21/TIM22）支持 PWM 输出，但无高级互补/死区输出；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))；引脚 AF 编号按对应 Datasheet Alternate function 表核对，半桥驱动需外加逻辑或专用驱动芯片。"
    pw_note = pwr_note or f"{label} 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）；上电顺序与 BOOT0/NRST 电平决定启动；Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM；进入低功耗前断开调试器以免漏电。"
    mo_note = motor_note or f"{label} 电机控制使用高级定时器互补 PWM（或外置 H 桥由通用 PWM 驱动）；栅极驱动/半桥芯片需外部供电并与 MCU 共地；死区时间按驱动器与 MOSFET 开关特性设置；电机 VM 加 100–470uF 电解 + 100nF，感性负载续流；编码器 A/B 用 TIM 编码器模式或 EXTI；相电流采样用 ADC 与 PWM 触发同步。"
    ba_note = batt_note or f"{label} 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。"
    cmds_base = _cmds(m, "STM32CubeMX -q project.ioc")
    put(key,
        adc=B(adc_inst, adc_pins, adc_regs, STM_ADC_APIS, _stm_errors(label, adv, hrtim, dac), adc_note, _cmds(m, "STM32CubeMX -q project.ioc  # ADC 通道与采样时间")),
        pwm=B(pwm_inst, pwm_pins, pwm_regs, STM_PWM_APIS, _stm_errors(label, adv, hrtim, dac), pwm_note, _cmds(m, "STM32CubeMX -q project.ioc  # TIM/PWM 配置")),
        power=B(f"{label} 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式",
                pwr_pins, pwr_regs, STM_PWR_APIS + ["HAL_PWR_PVD_Config()"], _stm_errors(label, adv, hrtim, dac)[:6] + ["低功耗唤醒后时钟未恢复导致 UART/ADC 异常", "PVD/BOR 阈值配置与电源跌落不匹配"], pw_note, cmds_base),
        motor=B(f"{label} 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样",
                motor_pins, [("TIM1_CR1" if adv else "TIM2_CR1"), ("TIM1_CCMR1" if adv else "TIM2_CCMR1"), ("TIM1_CCER" if adv else "TIM2_CCER"), ("TIM1_CCR1" if adv else "TIM2_CCR1"), ("TIM1_BDTR" if adv else "TIM2_PSC"), ("ADC_SQR1" if "ADC_SQR1" in adc_regs else adc_regs[1]), "GPIO 复用/AF 选择寄存器（按系列）"],
                STM_MOTOR_APIS[:6] if not adv else ["HAL_TIM_PWM_Start()", "HAL_TIMEx_PWMN_Start()", "HAL_TIMEx_ConfigBreakDeadTime()", "HAL_TIM_Encoder_Start()", "HAL_ADC_Start_DMA()", "HAL_TIM_GenerateEvent()", "__HAL_TIM_SET_COMPARE()"],
                _stm_errors(label, adv, hrtim, dac) + ["电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）", "H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）", "编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错）", "电机启动 Brownout/复位（供电去耦不足或电流超限）"], mo_note, _cmds(m, "STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器")),
        battery=B(f"{label} 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口",
                  batt_pins, [adc_regs[0], adc_regs[1], adc_regs[-1], "PWR_CR1", "RCC_CSR", "ADC_DR"], STM_BATT_APIS,
                  ["电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）", "充电板不充电/发热（5V 输入不足、电池过放或保护板触发）", "欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）", "Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）", "USB 与电池同时接入倒灌/发热（缺电源路径管理）", "分压电阻过大导致 ADC 输入阻抗误差"],
                  ba_note, _cmds(m, "STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置")),
        adc_internal=True, dac=dac, hrtim=hrtim)


stm("stm32-f0",
    "ADC1（12 位 SAR，最多约 16 通道，支持 VREFINT/温度传感器）",
    ["PA0–PA7（ADC_IN0–IN7，按封装）", "PB0/PB1（ADC_IN8/IN9，按封装）", "PC0–PC5（ADC_IN10–IN15，按封装）", "VREF+/VDDA（模拟参考与电源）", "VSSA/GND（模拟地）", "PA1（光敏/LDR 常用）"],
    ["ADC_CR", "ADC_CFGR1", "ADC_CHSELR", "ADC_SMPR", "ADC_DR", "ADC_ISR"],
    "TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM",
    ["PA8/PA9/PA10/PA11（TIM1_CH1–CH4）", "PB13/PB14/PB15（TIM1_CH1N–CH3N）", "PA6/PA7（TIM3_CH1/CH2）", "PB1（TIM3_CH4/TIM14_CH1）", "PA0/PA1（TIM2_CH1/CH2 或 ADC）", "PF0/PF1（HSE 晶振，非 PWM）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM3_CCMR1", "TIM14_CCMR1"],
    adv=True, hrtim=False, dac=False,
    motor_note="STM32F0 用 TIM1 互补 PWM 驱动半桥/H 桥，TIM3/TIM14 可做辅助 PWM；F030 等低端型号无高级互补时改用外置 H 桥；电机 VM 与 3.3V 分开供电并共地；编码器可用 TIM3 编码器模式或 EXTI；相电流采样用 ADC1 与 TIM1 触发同步。")

stm("stm32-f1",
    "ADC1/ADC2（12 位 SAR，F103 系列常见 16 通道，支持双 ADC 规则/注入模式）",
    ["PA0–PA7（ADC12_IN0–IN7）", "PB0/PB1（ADC12_IN8/IN9）", "PC0–PC5（ADC12_IN10–IN15）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR1", "ADC_CR2", "ADC_SMPR1", "ADC_SMPR2", "ADC_SQR1", "ADC_DR", "ADC_SR"],
    "TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM8_CH1–4，按型号）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM3_CCMR1"],
    adv=True, hrtim=False, dac=True,
    adc_note="STM32F1 的 ADC1/ADC2 为 12 位 SAR，规则组最多 16 通道、注入组最多 4 通道，支持双 ADC 同步采样；VREF+ 与 VDDA 去耦需 100nF+1uF，模拟引脚设 analog 并关闭上下拉；F103 高密度型号带 2 路 12 位 DAC，按具体型号核对；ADC 校准先执行再采样，采样时间按源阻抗选取。",
    motor_note="STM32F1 电机控制用 TIM1/TIM8 高级定时器互补 PWM + 死区/刹车（高密度型号带 TIM8），TIM2/TIM3/TIM4 可做辅助 PWM；编码器用 TIM2/TIM3/TIM4 编码器模式；电流采样用 ADC1/ADC2 与 TIM 触发同步；电机 VM 与 3.3V 分开供电并共地，栅极驱动需专用半桥驱动。")

stm("stm32-f2",
    "ADC1/ADC2/ADC3（12 位 SAR，支持三重 ADC 与高速采样）",
    ["PA0–PA7（ADC123_IN0–IN7）", "PB0/PB1（ADC12_IN8/IN9）", "PC0–PC5（ADC123_IN10–IN15）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR1", "ADC_CR2", "ADC_SMPR1", "ADC_SMPR2", "ADC_SQR1", "ADC_DR", "ADC_SR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2/TIM5_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM8_CH1–4）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM8_CCMR1"],
    adv=True, hrtim=False, dac=True,
    motor_note="STM32F2 用 TIM1/TIM8 高级定时器互补 PWM 与死区/刹车，TIM2/TIM5 为 32-bit 通用 PWM；编码器用 TIM2/TIM3/TIM4/TIM5 编码器模式；相电流采样可用 ADC1/ADC2 三重同步与定时器触发；以太网/USB 引脚与电机 PWM 引脚需做资源规划。")

stm("stm32-f3",
    "ADC1–ADC4（12 位 SAR，多通道；带 OPAMP1–4、COMP1–7 与 2 路 DAC）",
    ["PA0–PA7（ADC1/ADC2_IN1–IN8，按型号）", "PB0/PB1（ADC3/4 通道，按型号）", "PC0–PC5（ADC1/2_IN6–IN9 等）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1/PA7（OPAMP/COMP 输入，按封装）"],
    ["ADC_CFGR", "ADC_SMPR1", "ADC_SMPR2", "ADC_SQR1", "ADC_DR", "ADC_ISR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4 通用 PWM；F334 带 HRTIM1",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PA12/PA15/PB4/PB5（HRTIM 输出，F334 等）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "HRTIM_MCR（F334）", "TIM2_CCMR1"],
    adv=True, hrtim=True, dac=True,
    adc_note="STM32F3 带 ADC1–ADC4（按型号）、OPAMP1–4、COMP1–7 与 2 路 DAC；模拟前端优先用片内 OPAMP 做电流/电桥放大并用 COMP 做硬件过流保护；模拟引脚设 analog、关闭上下拉，VREF+/VDDA 加 100nF+1uF；F334 的 HRTIM 可做高分辨率数字电源 PWM，按 RM/DS 配置 HRTIM_MCR 与输出级。",
    motor_note="STM32F3 适合电机控制：TIM1/TIM8 互补 PWM + 死区/刹车，片内 OPAMP 放大电流采样、COMP 做硬件过流关断；F334 可用 HRTIM 高分辨率 PWM；编码器用 TIM2/TIM3/TIM4 编码器模式；三相半桥栅极驱动器与 VM 去耦按功率等级配置。")

stm("stm32-f4",
    "ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）",
    ["PA0–PA7（ADC123_IN0–IN7）", "PB0/PB1（ADC12_IN8/IN9）", "PC0–PC5（ADC123_IN10–IN15）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR1", "ADC_CR2", "ADC_SMPR1", "ADC_SMPR2", "ADC_SQR1", "ADC_DR", "ADC_SR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2/TIM5_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM8_CH1–4）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM8_CCMR1"],
    adv=True, hrtim=False, dac=True,
    adc_note="STM32F4 的 ADC1–ADC3 为 12 位 SAR，支持规则/注入组、三重同步与 DMA；DAC 为 12 位（按型号）；模拟引脚设 analog、关闭上下拉并配置采样时间；VREF+/VDDA 去耦 100nF+1uF；使用 DMA 时注意 D-Cache 若型号带 Cache（F4 一般无，F7/H7 有）需维护一致性。",
    motor_note="STM32F4 常用 TIM1/TIM8 高级定时器输出三相互补 PWM（死区/刹车），TIM2/TIM5 32-bit 做编码器或周期计时，TIM3/TIM4 做辅助 PWM；相电流采样可用 ADC1/ADC2 与 TIM1 触发同步；栅极驱动器需外部供电、自举电容与死区按 MOSFET 参数整定。")

stm("stm32-f7",
    "ADC1–ADC3（12 位 SAR，多通道，支持 DMA 与三重模式；2 路 DAC）",
    ["PA0–PA7（ADC123_IN0–IN7）", "PB0/PB1（ADC12_IN8/IN9）", "PC0–PC5（ADC123_IN10–IN15）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR1", "ADC_CR2", "ADC_SMPR1", "ADC_SMPR2", "ADC_SQR1", "ADC_DR", "ADC_SR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4 通用 PWM",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2/TIM5_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM8_CH1–4）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM8_CCMR1"],
    adv=True, hrtim=False, dac=True,
    adc_note="STM32F7 的 ADC1–ADC3 为 12 位 SAR，带 L1 D-Cache 时 ADC DMA 缓冲需按 Cache 行对齐并 clean/invalidate 或放 DTCM；DAC 12 位按型号；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；采样时间按源阻抗配置，高阻信号加运放缓冲。",
    motor_note="STM32F7 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM5 32-bit 做编码器/周期计时；ADC 电流采样用 DMA 时注意 D-Cache 一致性（缓冲放 DTCM 或 clean/invalidate）；L1 Cache 与 ART 加速下定时器中断延迟需实测；电机 VM 去耦与栅极驱动按功率级设计。")

stm("stm32-g0",
    "ADC1（12 位 SAR，最多约 19 通道，部分型号带 DAC/COMP）",
    ["PA0–PA7（ADC_IN0–IN7，按封装）", "PB0/PB1（ADC_IN8/IN9）", "PC0–PC5（ADC_IN10–IN15）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR", "ADC_CFGR1", "ADC_CHSELR", "ADC_SMPR", "ADC_DR", "ADC_ISR"],
    "TIM1（高级互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA6/PA7（TIM3_CH1/2）", "PB1（TIM3_CH4/TIM14_CH1）", "PA0/PA1（TIM2_CH1/2 或 ADC，按型号）", "PB6/PB7（I2C1/TIM16/17，按型号）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM3_CCMR1", "TIM14_CCMR1"],
    adv=True, hrtim=False, dac=False,
    adc_note="STM32G0 的 ADC1 为 12 位 SAR，支持硬件过采样与模拟看门狗；带 COMP（按具体型号与封装），无内置 DAC（用 PWM+RC 或外置 DAC）；模拟引脚设 analog、关闭上下拉，VREF+/VDDA 去耦 100nF+1uF；采样时间与过采样配置结合以提高分辨率/抑制噪声。",
    motor_note="STM32G0 用 TIM1 高级互补 PWM（死区/刹车）驱动半桥，TIM3/TIM14/TIM16/TIM17 做辅助 PWM；按 G0 定时器表分配通道与引脚；相电流采样用 ADC1 与 TIM1 触发同步，COMP 可做硬件过流保护；编码器可用 TIM3 编码器模式或 EXTI。")

stm("stm32-g4",
    "ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）",
    ["PA0–PA7（ADC12_IN1–IN8 等，按型号）", "PB0/PB1（ADC3/4 通道，按封装）", "PC0–PC5（ADC1/2_IN6–IN9 等）", "PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）", "VREF+/VDDA（参考与模拟电源）", "PA1/PA7（OPAMP/COMP 输入，按封装）"],
    ["ADC_CR", "ADC_CFGR", "ADC_SMPR1", "ADC_SMPR2", "ADC_SQR1", "ADC_DR", "ADC_ISR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；G474/G484 带 HRTIM1",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2_CH1–4）", "PA6/PA7（TIM3/TIM8_CH1/CH1N）", "PC6–PC9（TIM3/TIM8）", "PE0–PE15（HRTIM 输出，按封装）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "HRTIM_MCR（G474）", "HRTIM_CPT1CR（G474）", "TIM2_CCMR1"],
    adv=True, hrtim=True, dac=True,
    adc_note="STM32G4 模拟外设丰富：ADC1–ADC5（按型号）、OPAMP1–6、COMP1–7、DAC1–4；OPAMP 可用于电流/电桥放大，COMP 用于硬件过流关断，CORDIC/FMAC 加速 FOC 与滤波运算；模拟引脚设 analog 并关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；HRTIM 输出需配置 HRTIM_MCR 与死区/故障输入。",
    motor_note="STM32G4 是电机/FOC 常用系列：TIM1/TIM8 或 HRTIM（G474/G484）输出互补 PWM，OPAMP 放大相电流/母线电流，COMP 做硬件过流刹车，ADC 与 PWM 触发同步采样；编码器用 TIM2/TIM3/TIM4 编码器模式；栅极驱动器与 VM 去耦、死区时间按功率级整定。")

stm("stm32-h5",
    "ADC1/ADC2（12 位 SAR，按型号/封装通道数不同）与 DAC/OPAMP（按具体型号）",
    ["PA0–PA7（ADC 通道，按封装）", "PB0/PB1（ADC 通道，按封装）", "PC0–PC5（ADC 通道，按封装）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR", "ADC_CFGR", "ADC_SMPR1", "ADC_SQR1", "ADC_DR", "ADC_ISR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM17 通用 PWM",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM3/TIM8）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM3_CCMR1"],
    adv=True, hrtim=False, dac=True,
    adc_note="STM32H5 的 ADC 与模拟外设按具体型号（H563/H503 等）有差异，DAC/OPAMP 以 DS 与 CubeH5 为准确认；TrustZone 下安全/非安全访问需配置 GPIO 安全属性与外设安全属性；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；IDAU/SAU/GTZC 配置错误会导致外设访问异常。",
    motor_note="STM32H5 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM3/TIM4 做编码器/辅助 PWM；TrustZone 下电机控制外设与 GPIO 需划分安全/非安全属性并用 GTZC 保护；相电流采样用 ADC 与 PWM 触发同步；栅极驱动器与 VM 去耦按功率级配置。")

stm("stm32-h7",
    "ADC1–ADC3（16 位 SAR，部分型号/通道 12 位配置；DAC 12 位按型号）",
    ["PA0–PA7（ADC12_INP/INN，按型号）", "PB0/PB1（ADC 通道，按封装）", "PC0–PC5（ADC123_INP，按封装）", "PF0–PF15（ADC 与 FMC 复用，按封装）", "VREF+/VDDA（参考与模拟电源）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR", "ADC_CFGR", "ADC_SMPR1", "ADC_SMPR2", "ADC_SQR1", "ADC_DR", "ADC_ISR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；部分 H7A3/H7B3 带 HRTIM",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2/TIM5_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM3/TIM8）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM8_CCMR1"],
    adv=True, hrtim=True, dac=True,
    adc_note="STM32H7 的 ADC1–ADC3 支持 16 位分辨率（按型号/通道可配），带 L1 D-Cache 时 ADC DMA 缓冲需放 DTCM 或做 D-Cache clean/invalidate；DAC 12 位按型号；VDDA/VREF+ 去耦 100nF+1uF 并远离数字噪声源；双核型号需用 HSEM 协调 ADC 与 GPIO 访问。",
    motor_note="STM32H7 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM5 32-bit 做编码器/周期计时；H7A3/H7B3 可用 HRTIM；相电流采样用 ADC 与 PWM 触发同步，DMA 缓冲注意 D-Cache 一致性；双核 H745/747 共享定时器/GPIO 需 HSEM 协调；栅极驱动器与 VM 去耦按功率级设计。")

stm("stm32-l0",
    "ADC（12 位 SAR，最多约 16 通道；部分型号带 DAC/COMP）",
    ["PA0–PA7（ADC_IN0–IN7，按封装）", "PB0/PB1（ADC_IN8/IN9）", "PC0–PC5（ADC_IN10–IN15）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR", "ADC_CFGR1", "ADC_CHSELR", "ADC_SMPR", "ADC_DR", "ADC_ISR"],
    "TIM2（32-bit）、TIM3、TIM6/TIM7（基本）、TIM21/TIM22 通用 PWM 与 LPTIM1（无高级互补定时器）",
    ["PA0/PA1/PA2/PA3（TIM2_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PA5（TIM2_CH1/ETR 复用）", "PB0/PB1（TIM3_CH3/4）", "PA8（普通 IO/MCO，按 AF 表）", "PB6/PB7（I2C1/普通 IO）"],
    ["TIM2_CR1", "TIM2_PSC", "TIM2_ARR", "TIM2_CCMR1", "TIM2_CCER", "TIM3_CCMR1", "LPTIM1_CR"],
    adv=False, hrtim=False, dac=True,
    adc_note="STM32L0 的 ADC 为 12 位 SAR（按型号带 DAC/COMP），支持低功耗自动唤醒与模拟看门狗；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；低功耗采样时注意 ADC 时钟源与唤醒时间；未用引脚配置为模拟输入以降低漏电。",
    motor_note="STM32L0 无高级互补定时器：小功率电机用 TIM2/TIM3 通用 PWM 驱动外置 H 桥（DRV8833/TB6612），或用 LPTIM1 低功耗 PWM；编码器可用 TIM2/TIM3 编码器模式或 EXTI；相电流采样用 ADC 与定时器触发；半桥/三相应用建议选带高级定时器的系列或外加驱动逻辑。")

stm("stm32-l1",
    "ADC1（12 位 SAR，多通道；带 DAC、OPAMP/COMP 与 LCD 控制器，按型号）",
    ["PA0–PA7（ADC_IN0–IN7）", "PB0/PB1（ADC_IN8/IN9）", "PC0–PC5（ADC_IN10–IN15）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR1", "ADC_CR2", "ADC_SMPR1", "ADC_SQR1", "ADC_DR", "ADC_SR"],
    "TIM2/TIM3/TIM4/TIM5（32-bit 按型号）、TIM9–TIM11 通用 PWM 与 LPTIM1（无高级互补定时器）",
    ["PA0–PA3（TIM2_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PA8–PA11（普通 IO/其他复用，按 AF 表）", "PB0/PB1（TIM3_CH3/4）", "PC6–PC9（普通 IO/OTHER，按 AF 表）"],
    ["TIM2_CR1", "TIM2_PSC", "TIM2_ARR", "TIM2_CCMR1", "TIM2_CCER", "TIM3_CCMR1", "LPTIM1_CR"],
    adv=False, hrtim=False, dac=True,
    adc_note="STM32L1 的 ADC1 为 12 位 SAR，部分型号带 DAC/OPAMP/COMP 与 LCD 控制器；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；LCD 段码引脚与模拟输入复用需按封装规划，低功耗采样注意时钟与唤醒时间。",
    motor_note="STM32L1 无高级互补定时器：电机驱动用 TIM2/TIM3/TIM4 通用 PWM 控制外置 H 桥，LPTIM1 可做低功耗 PWM；编码器可用 TIM2/TIM3/TIM4 编码器模式；相电流采样用 ADC1 与定时器触发；半桥/三相应用建议外加驱动逻辑或选用带高级定时器的系列。")

stm("stm32-l4",
    "ADC1–ADC3（12 位 SAR，多通道；OPAMP1/2、COMP1/2 与 2 路 DAC，按型号）",
    ["PA0–PA7（ADC123_IN1–IN8，按型号）", "PB0/PB1（ADC1_IN9 等，按封装）", "PC0–PC5（ADC123_IN1–IN15，按型号）", "PF0–PF15（ADC/OSC 复用，按封装）", "VREF+/VDDA（参考与模拟电源）", "PA1/PA7（OPAMP/COMP 输入，按封装）"],
    ["ADC_CR", "ADC_CFGR", "ADC_SMPR1", "ADC_SMPR2", "ADC_SQR1", "ADC_DR", "ADC_ISR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2/TIM5_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM3/TIM8）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM8_CCMR1", "LPTIM1_CR"],
    adv=True, hrtim=False, dac=True,
    adc_note="STM32L4/L4+ 的 ADC1–ADC3 为 12 位 SAR，带 OPAMP1/2、COMP1/2 与 2 路 12 位 DAC（按型号）；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；低功耗场景可用 LPTIM 触发 ADC 或用 Stop 模式 + RTC 唤醒；L4+ 带 GFXMMU/Chrom-ART，注意总线与 DMA 资源。",
    motor_note="STM32L4/L4+ 用 TIM1/TIM8 高级互补 PWM + 死区/刹车驱动半桥，TIM2/TIM3/TIM4 做编码器/辅助 PWM，LPTIM 做低功耗 PWM；OPAMP 放大电流采样、COMP 做硬件过流保护；相电流采样与 PWM 触发同步；电池供电时注意 VM 与 3.3V 分开并共地。")

stm("stm32-l5",
    "ADC1/ADC2（14 位 SAR，按型号配置；OPAMP/COMP 与 DAC 按具体型号）",
    ["PA0–PA7（ADC 通道，按封装）", "PB0/PB1（ADC 通道，按封装）", "PC0–PC5（ADC 通道，按封装）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR", "ADC_CFGR", "ADC_SMPR1", "ADC_SQR1", "ADC_DR", "ADC_ISR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM1/2/3",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM3/TIM8）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM8_CCMR1"],
    adv=True, hrtim=False, dac=True,
    adc_note="STM32L5 的 ADC 支持 14 位分辨率（按型号/模式），部分型号带 OPAMP/COMP/DAC；TrustZone 下安全/非安全外设与 GPIO 属性需配置（GTZC/GPIO 安全属性）；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；低功耗采样可用 LPTIM 触发或 Stop + RTC 唤醒。",
    motor_note="STM32L5 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM3/TIM4 做编码器/辅助 PWM；TrustZone 下电机控制外设/GPIO 划分安全属性并用 GTZC 保护；相电流采样用 ADC（与 PWM 触发同步）；栅极驱动器与 VM 去耦按功率级设计，低功耗场景注意 Stop 模式下定时器状态。")

stm("stm32-u0-u5",
    "ADC（U0 12 位 / U5 14 位 SAR，按型号通道数不同；U5 带 OPAMP/COMP/DAC，按具体型号）",
    ["PA0–PA7（ADC 通道，按封装）", "PB0/PB1（ADC 通道，按封装）", "PC0–PC5（ADC 通道，按封装）", "PG0–PG15（U5 按封装复用）", "VREF+/VDDA（参考与模拟电源）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR", "ADC_CFGR", "ADC_SMPR1", "ADC_SQR1", "ADC_DR", "ADC_ISR"],
    "TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM（U0/U5 按型号）",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM3/TIM8）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM3_CCMR1"],
    adv=True, hrtim=False, dac=True,
    adc_note="STM32U0/U5 的 ADC 分辨率与通道数不同（U0 12 位、U5 14 位，按型号），U5 带 OPAMP/COMP/DAC（按具体型号）；U5 有 TrustZone，需配置 GPIO/外设安全属性与 GTZC；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；低功耗采样可用 LPTIM 触发或 Stop 模式。",
    motor_note="STM32U0/U5 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM3/TIM4 做编码器/辅助 PWM；U5 的 TrustZone 需划分电机外设/GPIO 安全属性；相电流采样用 ADC 与 PWM 触发同步；低功耗产品可用 Stop 模式保持状态并靠 EXTI/RTC 唤醒；栅极驱动器与 VM 去耦按功率级设计。")

stm("stm32-wb-wl",
    "ADC（12 位 SAR，按型号；WB 带 OPAMP/COMP，WL 面向无线低功耗）",
    ["PA0–PA7（ADC 通道，按封装）", "PB0/PB1（ADC 通道，按封装）", "PC0–PC5（ADC 通道，按封装）", "PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号）", "VREF+/VDDA（参考与模拟电源）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR", "ADC_CFGR", "ADC_SMPR1", "ADC_SQR1", "ADC_DR", "ADC_ISR"],
    "TIM1/TIM2/TIM16/TIM17（按型号）通用/高级 PWM 与 LPTIM1/2",
    ["PA8–PA11（TIM1_CH1–4，按型号）", "PA0–PA3（TIM2_CH1–4）", "PB6–PB9（TIM16/17 或普通 IO，按 AF 表）", "PA6/PA7（TIM16/17，按型号）", "PB13–PB15（SPI2/普通 IO，按型号）", "PC6–PC9（普通 IO/TIM，按 AF 表）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "LPTIM1_CR"],
    adv=True, hrtim=False, dac=False,
    adc_note="STM32WB/WL 的 ADC 为 12 位 SAR，WB 带 OPAMP/COMP，WL 侧重无线低功耗（Sub-GHz/BLE 按型号）；射频与模拟共用电源/GPIO 时需按 AN/DS 做滤波与隔离；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；低功耗采样用 LPTIM 或 Stop 模式 + RTC 唤醒。",
    motor_note="STM32WB/WL 的 TIM1/TIM2/TIM16/TIM17 可输出 PWM，但无线型号资源有限：小功率电机/执行器用外置 H 桥 + 通用 PWM，LPTIM 可做低功耗 PWM；编码器用 EXTI/TIM 编码器模式（按型号支持）；射频发射与电机启动大电流不要共用弱电源，VM 与 3.3V 分开供电并共地。")

stm("stm32-mp1",
    "ADC1/ADC2（16 位 SAR，按型号；M4 侧与 Linux IIO 均可访问，DAC 按型号）",
    ["PA0–PA7（ADC 通道，按封装）", "PF0–PF15（ADC/复用，按封装）", "PC0–PC5（ADC 通道，按封装）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1（光敏/电池分压常用）"],
    ["ADC_CR", "ADC_CFGR", "ADC_SMPR1", "ADC_SQR1", "ADC_DR", "ADC_ISR"],
    "TIM1/TIM8 高级互补 PWM、TIM2–TIM5 通用 PWM（M4 侧）与 Linux PWM 子系统",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2/TIM5_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM3/TIM8）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM8_CCMR1"],
    adv=True, hrtim=False, dac=True,
    adc_note="STM32MP1 的 ADC1/ADC2 为 16 位 SAR（按型号），M4 侧可用 HAL/LL，Linux 侧通过 IIO 访问（/sys/bus/iio/devices/）；注意 Linux 与 M4 的引脚/外设资源划分（设备树 reserved-memory/rpmsg）；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；DAC 按具体型号核对。",
    motor_note="STM32MP1 电机控制可由 M4 侧 TIM1/TIM8 互补 PWM 完成，Linux 侧用 PWM 子系统控制风扇/舵机；M4 与 Linux 共享 GPIO 需在设备树中划分归属并用 rpmsg/remoteproc 协作；相电流采样用 ADC + PWM 触发同步；功率驱动器与 VM 去耦按功率级设计。")

stm("stm32-cross",
    "STM32 跨系列 ADC/DAC/OPAMP/COMP 差异：F0/G0/L0/L4/H5/H7/U5 的通道数、分辨率与寄存器布局不同",
    ["PA0–PA7（ADC 通道，跨系列常见）", "PB0/PB1（ADC 通道，按封装）", "PC0–PC5（ADC 通道，按封装）", "VREF+/VDDA（参考与模拟电源）", "VSSA/GND（模拟地）", "PA1/PA7（OPAMP/COMP 输入，按系列）"],
    ["ADC_CR", "ADC_CFGR", "ADC_SMPR1", "ADC_SQR1", "ADC_DR", "ADC_ISR", "ADC_CR1（F1/F4 等）", "ADC_SR（F1/F4 等）"],
    "STM32 跨系列定时器：TIM1/TIM8 高级互补、TIM2/TIM5 32-bit、TIM3/TIM4 通用、LPTIM 低功耗；G4/F3/F334 带 HRTIM",
    ["PA8–PA11（TIM1_CH1–4）", "PB13–PB15（TIM1_CH1N–3N）", "PA0–PA3（TIM2_CH1–4）", "PA6/PA7（TIM3_CH1/2）", "PB6–PB9（TIM4_CH1–4）", "PC6–PC9（TIM3/TIM8）"],
    ["TIM1_CR1", "TIM1_PSC", "TIM1_ARR", "TIM1_CCMR1", "TIM1_BDTR", "TIM2_CCMR1", "TIM8_CCMR1"],
    adv=True, hrtim=True, dac=True,
    adc_note="STM32 各系列 ADC 寄存器布局不同：F1/F2/F4/F7/L1 使用 ADC_CR1/CR2/SMPR/SQR/DR/SR，F0/G0/L0 使用 ADC_CR/CFGR1/CHSELR，G4/L4/L5/H5/H7/U5 使用 ADC_CR/CFGR/SMPR/SQR/DR/ISR；通道号、分辨率（12/14/16 位）与内部通道（VREFINT/温度）按系列 RM 核对；模拟引脚配置与 VDDA/VREF+ 去耦原则一致。",
    pwm_note="STM32 跨系列 PWM 差异：F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L4/L5/U0/U5/WB/WL 带 TIM1/TIM8 高级互补（L0/L1 无），TIM2/TIM5 为 32-bit，G4/F3(F334)/H7A3 带 HRTIM；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))，时钟树与 APB 倍频按系列查 RM；引脚 AF 表与封装不同，迁移时逐项重算。")

SUPPORT["stm32-cross"]["hrtim"] = True


# ===================================================================== RP2040 / RP2350
put("rp2040",
    adc=B("ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；输入范围 0–3.3V（ADC_AVDD）",
          ["GPIO26/ADC0（A0）", "GPIO27/ADC1（A1）", "GPIO28/ADC2（A2）", "GPIO29/ADC3（A3）", "ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF）", "GPIO30–GPIO39（非 ADC，普通 GPIO，按 Pico 板级）"],
          ["ADC_CS", "ADC_RESULT", "ADC_FCS", "ADC_FIFO", "ADC_DIV", "ADC_INTR"],
          ["adc_init()", "adc_gpio_init()", "adc_select_input()", "adc_read()", "adc_set_clkdiv()", "adc_set_temp_sensor_enabled()", "adc_fifo_setup()"],
          ["ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长）", "ADC 输入超过 3.3V 损坏（无 5V 耐压）", "读数为 0 或满量程（未 adc_gpio_init 或通道选择错）", "温度传感器读数未校准（仅作相对温升参考）", "DMA/FIFO 溢出（未及时读 ADC_FIFO）", "Wi-Fi/数字噪声耦合导致 ADC 底噪升高"],
          "RP2040 的 ADC 只有 4 个外部通道 GPIO26–29 + 内部温度传感器，参考电压来自 3.3V ADC_AVDD（不是外部 VREF 引脚）；GPIO26–29 同时也是普通数字 IO，模拟使用时避免数字切换；高阻分压需加 100nF 与采样时间/多次平均；输入不得超过 3.3V，5V 信号必须分压/电平转换。",
          _cmds(R2.SUB["rp2040"], "cmake -B build -DPICO_BOARD=pico", "picotool info -a build/firmware.uf2")),
    pwm=B("PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射",
          ["GPIO0/GPIO1（PWM0A/0B）", "GPIO2/GPIO3（PWM1A/1B）", "GPIO6/GPIO7（PWM3A/3B）", "GPIO14/GPIO15（PWM7A/7B）", "GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级）", "GPIO22–GPIO25（PWM 或普通 IO，Pico 排针）"],
          ["PWM_CH0_CSR", "PWM_CH0_DIV", "PWM_CH0_CC", "PWM_CH0_TOP", "PWM_EN", "PWM_INTR"],
          ["pwm_set_wrap()", "pwm_set_chan_level()", "pwm_set_enabled()", "pwm_set_clkdiv()", "pwm_set_gpio_level()", "pwm_init()", "pwm_set_polarity()", "pwm_clear_irq()"],
          ["PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）", "PWM 频率错（clk_sys 分频/wrap 计算错误）", "舵机抖动（50Hz 周期误差或 5V 供电不足）", "GPIO 作为 PWM 时与 I2C/SPI/UART 复用冲突", "占空比最大/最小边界（CC=TOP 时恒高）", "PIO 与 PWM 同时使用导致状态机/通道资源不足"],
          "RP2040 有 8 个 PWM slice（16 通道），同一 slice 的 A/B 共享频率与 wrap，占空比独立；PWM 时钟来自 clk_sys 经 DIV 分频；50Hz 舵机可用 wrap=20000-1、DIV 按 125MHz/1MHz 计算 15 bit；Pico 板上 GPIO 经排针引出，注意与默认 I2C/UART/SPI 引脚冲突；WS2812 建议用 PIO。",
          _cmds(R2.SUB["rp2040"], "cmake -B build -DPICO_BOARD=pico", "picotool info -a build/firmware.uf2")),
    power=B("Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V",
            ["VBUS（USB 5V 输入，经二极管/开关到 VSYS）", "VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V）", "3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）", "3V3_EN（Pico 板上稳压器使能，拉低关断）", "GND（数字地/模拟地，AGND 单点汇接）", "RUN（复位，Pico 板按钮，低有效）"],
            ["CLOCKS_CLK_SYS_CTRL", "CLOCKS_SLEEP_EN0", "CLOCKS_SLEEP_EN1", "PADS_BANK0_GPIOx（DORMANT/IE 配置）", "RESETS_RESET", "WATCHDOG_CTRL"],
            ["sleep_ms()", "sleep_us()", "clocks_set_used()", "set_sys_clock_khz()", "watchdog_enable()", "watchdog_update()", "reset_block()", "unreset_block_wait()"],
            ["Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大）", "3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）", "VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）", "3V3_EN 被拉低导致 3.3V 无输出", "低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空）", "Watchdog/复位后外设未重新初始化"],
            "Pico 的 VBUS 与 VSYS 之间有二极管，外部给 VSYS 供电时不要同时让 VBUS 倒灌；3V3 LDO/DC-DC 输出能力有限（约数百 mA），舵机/电机/WS2812 必须独立供电并共地；RP2040 内核 1.1V 由板载稳压器从 3V3 产生，勿外接；低功耗时配置 GPIO DORMANT 与时钟门控并关闭外设。",
            _cmds(R2.SUB["rp2040"], "cmake -B build -DPICO_BOARD=pico", "picotool info -a build/firmware.uf2")),
    motor=B("PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器",
            ["GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）", "GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）", "GPIO6/GPIO7（步进脉冲/方向或舵机）", "GPIO14/GPIO15（编码器 A/B 或限位输入）", "GPIO26/GPIO27（ADC0/ADC1 电流采样）", "GPIO16–GPIO21（PIO/普通 GPIO 控制）"],
            ["PWM_CH0_CSR", "PWM_CH0_CC", "PWM_CH0_TOP", "PWM_EN", "PIO0_CTRL", "PIO0_SM0_INSTR", "ADC_RESULT"],
            ["pwm_set_wrap()", "pwm_set_chan_level()", "pwm_set_enabled()", "gpio_init()", "gpio_set_dir()", "gpio_put()", "pio_sm_put_blocking()", "adc_read()"],
            ["电机不转（H 桥使能/方向脚错或占空比为 0）", "H 桥发烫（无死区/续流或电机电流超限）", "Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）", "编码器丢步（无上拉/抖动/PIO 状态机配置错）", "PWM slice A/B 共享频率导致双路频率不能独立设置", "GPIO 与默认 I2C/UART/SPI 引脚冲突"],
            "RP2040 用 PWM slice 或 PIO 输出电机控制信号，再经外置 H 桥/步进驱动器驱动电机；电机 VM 与 Pico 3V3 必须分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器可用 PIO 或 GPIO 中断；电流采样用 ADC0–ADC3 分压/运放调理；切勿用 GPIO 直接驱动电机。",
            _cmds(R2.SUB["rp2040"], "cmake -B build -DPICO_BOARD=pico", "picotool info -a build/firmware.uf2")),
    battery=B("单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；USB 5V 与电池路径需管理",
              ["GPIO26/ADC0（电池分压采样 A0）", "GPIO27/ADC1（NTC/电流采样 A1）", "VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）", "VBUS（USB 5V 输入，经二极管到 VSYS）", "3V3（板载稳压输出，供系统与外设）", "GND（数字地/模拟地，AGND 单点汇接）"],
              ["ADC_CS", "ADC_RESULT", "ADC_FCS", "CLOCKS_SLEEP_EN0", "WATCHDOG_CTRL", "PADS_BANK0_GPIOx"],
              ["adc_init()", "adc_gpio_init()", "adc_select_input()", "adc_read()", "sleep_ms()", "watchdog_enable()", "watchdog_update()"],
              ["电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）", "充电模块发热/不充电（5V 不足、电池过放或保护板触发）", "Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）", "过放损坏（无保护板或欠压保护未实现）", "USB 与电池同时接入倒灌/发热（缺电源路径管理）", "低功耗电流偏高（外设未断电/GPIO 浮空）"],
              "单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；Pico 的 VSYS 输入范围 1.8–5.5V，电池可经保护板/充电模块（如 TP4056 + 电源路径或 IP5306）接 VSYS；电池分压到 0–3.3V（100k/100k + 100nF）接 ADC0/ADC1；充电板与保护板按电池规格选型，避免 VBUS 与电池倒灌；低功耗时关闭外设并配置 GPIO。",
              _cmds(R2.SUB["rp2040"], "cmake -B build -DPICO_BOARD=pico", "picotool info -a build/firmware.uf2")),
    adc_internal=True, dac=False, hrtim=False)

put("rp2350",
    adc=B("ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；输入范围 0–3.3V（ADC_AVDD）",
          ["GPIO26/ADC0（A0）", "GPIO27/ADC1（A1）", "GPIO28/ADC2（A2）", "GPIO29/ADC3（A3）", "ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF）", "GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC）"],
          ["ADC_CS", "ADC_RESULT", "ADC_FCS", "ADC_FIFO", "ADC_DIV", "ADC_INTR"],
          ["adc_init()", "adc_gpio_init()", "adc_select_input()", "adc_read()", "adc_set_clkdiv()", "adc_set_temp_sensor_enabled()", "adc_fifo_setup()"],
          ["ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）", "ADC 输入超过 3.3V 损坏（无 5V 耐压）", "读数为 0 或满量程（未 adc_gpio_init 或通道选择错）", "温度传感器读数未校准（仅作相对温升参考）", "DMA/FIFO 溢出（未及时读 ADC_FIFO）", "ADC 与数字 IO 切换导致采样噪声"],
          "RP2350 的 ADC 外部通道仍为 GPIO26–29（4 通道）+ 片内温度传感器，参考来自 3.3V ADC_AVDD；Pico 2 有 GPIO40–47 等新增引脚但不是 ADC；模拟输入不得超过 3.3V；高阻分压加 100nF 并多次平均；保留 pico-sdk 2.1.x 同一套 ADC API，按 PICO_BOARD/PICO_PLATFORM 选择构建。",
          _cmds(R2.SUB["rp2350"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    pwm=B("PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射",
          ["GPIO0/GPIO1（PWM0A/0B）", "GPIO2/GPIO3（PWM1A/1B）", "GPIO6/GPIO7（PWM3A/3B）", "GPIO14/GPIO15（PWM7A/7B）", "GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级）", "GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图）"],
          ["PWM_CH0_CSR", "PWM_CH0_DIV", "PWM_CH0_CC", "PWM_CH0_TOP", "PWM_EN", "PWM_INTR"],
          ["pwm_set_wrap()", "pwm_set_chan_level()", "pwm_set_enabled()", "pwm_set_clkdiv()", "pwm_set_gpio_level()", "pwm_init()", "pwm_set_polarity()", "pwm_clear_irq()"],
          ["PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）", "PWM 频率错（clk_sys 分频/wrap 计算错误）", "舵机抖动（50Hz 周期误差或 5V 供电不足）", "同一 slice A/B 频率共享导致配置冲突", "GPIO 与 I2C/SPI/UART 默认复用冲突", "PIO 与 PWM 同时使用导致资源不足"],
          "RP2350 有 12 个 PWM slice（24 通道，比上一代的 8 个更多），同一 slice 的 A/B 共享频率与 wrap；Pico 2 的 GPIO 编号延伸到 40–47，按 Pico 2 引脚图与外设复用表核对；PWM 时钟来自 clk_sys 经 DIV 分频；50Hz 舵机建议 wrap=20000-1 并匹配 DIV；WS2812 可用 PIO。",
          _cmds(R2.SUB["rp2350"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    power=B("Pico 2 电源树：USB 5V（VBUS）→ 3.3V 稳压器 → RP2350 内核 1.1V 稳压；VSYS 支持宽压输入与低功耗域",
            ["VBUS（USB 5V 输入，经二极管/开关到 VSYS）", "VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V）", "3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限）", "3V3_EN（稳压器使能控制）", "GND/AGND（数字地/模拟地单点汇接）", "RUN（复位，低有效）"],
            ["POWMAN_*（电源管理控制/状态，按 TRM）", "CLOCKS_SLEEP_EN0", "CLOCKS_SLEEP_EN1", "PADS_BANK0_GPIOx（ISO/IE 低功耗配置）", "RESETS_RESET", "WATCHDOG_CTRL"],
            ["sleep_ms()", "sleep_us()", "set_sys_clock_khz()", "clocks_set_used()", "watchdog_enable()", "watchdog_update()", "reset_block()", "unreset_block_wait()"],
            ["Brownout/复位（VSYS 跌落或电机/射频瞬态电流大）", "3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）", "VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意）", "3V3_EN 被拉低导致 3.3V 无输出", "低功耗电流偏高（GPIO 未 ISO/DORMANT、外设时钟未关）", "内核电压/时钟切换配置错误导致启动失败"],
            "Pico 2 的 VSYS 支持 1.8–5.5V 输入，电池可经保护板/充电模块接入；3V3 稳压输出能力有限，舵机/电机/WS2812 必须独立供电并共地；RP2350 内核电源由板载稳压器产生，并有 POWMAN 电源管理域（按 TRM 配置低功耗/唤醒）；外部给 VSYS 供电时避免 VBUS 倒灌；低功耗前后按 pico-sdk 配置时钟与 GPIO ISO。",
            _cmds(R2.SUB["rp2350"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    motor=B("PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器",
            ["GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）", "GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）", "GPIO6/GPIO7（步进脉冲/方向或舵机）", "GPIO14/GPIO15（编码器 A/B 或限位输入）", "GPIO26/GPIO27（ADC0/ADC1 电流采样）", "GPIO40–GPIO47（Pico 2 新增 GPIO，按引脚图使用）"],
            ["PWM_CH0_CSR", "PWM_CH0_CC", "PWM_CH0_TOP", "PWM_EN", "PIO0_CTRL", "PIO0_SM0_INSTR", "ADC_RESULT"],
            ["pwm_set_wrap()", "pwm_set_chan_level()", "pwm_set_enabled()", "gpio_init()", "gpio_set_dir()", "gpio_put()", "pio_sm_put_blocking()", "adc_read()"],
            ["电机不转（H 桥使能/方向脚错或占空比为 0）", "H 桥发烫（无死区/续流或电机超流）", "Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）", "编码器丢步（无上拉/抖动/PIO 配置错）", "PWM slice A/B 共享频率导致双路频率不可独立", "GPIO 与新增 GPIO40–47 的板级引脚图不匹配"],
            "RP2350 有 12 个 PWM slice（24 通道）与 PIO，可输出多路电机/舵机控制；电机功率级必须用外置 H 桥/步进驱动器，VM 与 3V3 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器可用 PIO 或 GPIO 中断；电流采样用 ADC0–ADC3；Pico 2 新增 GPIO 按 Pico 2 引脚图布局。",
            _cmds(R2.SUB["rp2350"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    battery=B("单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理",
              ["GPIO26/ADC0（电池分压采样 A0）", "GPIO27/ADC1（NTC/电流采样 A1）", "VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）", "VBUS（USB 5V 输入，经二极管到 VSYS）", "3V3（板载稳压输出，供系统与外设）", "GND/AGND（数字地/模拟地单点汇接）"],
              ["ADC_CS", "ADC_RESULT", "ADC_FCS", "POWMAN_*（电源管理，按 TRM）", "CLOCKS_SLEEP_EN0", "WATCHDOG_CTRL"],
              ["adc_init()", "adc_gpio_init()", "adc_select_input()", "adc_read()", "sleep_ms()", "watchdog_enable()", "watchdog_update()"],
              ["电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）", "充电模块发热/不充电（5V 不足、过放或保护板触发）", "Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）", "过放损坏（无保护板或欠压保护未实现）", "USB 与电池同时接入倒灌/发热（缺电源路径管理）", "低功耗电流偏高（POWMAN/GPIO 低功耗配置未完成）"],
              "单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；Pico 2 的 VSYS 输入 1.8–5.5V，电池经保护板/充电模块接 VSYS；电池分压到 0–3.3V（100k/100k + 100nF）接 ADC0/ADC1；充电板与保护板按电池规格选型，避免 VBUS 与电池倒灌；低功耗用 POWMAN 与时钟/GPIO ISO 配置（按 TRM）。",
              _cmds(R2.SUB["rp2350"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    adc_internal=True, dac=False, hrtim=False)

put("rp2040-rp2350-cross",
    adc=B("RP2040 与 RP2350 跨代 ADC：均为 ADC0–ADC3（GPIO26–29）+ 温度传感器，12 位 SAR；参考均来自 3.3V ADC_AVDD",
          ["GPIO26/ADC0（A0，两代相同）", "GPIO27/ADC1（A1，两代相同）", "GPIO28/ADC2（A2，两代相同）", "GPIO29/ADC3（A3，两代相同）", "ADC_AVDD/AGND（3.3V 模拟电源与模拟地）", "GPIO40–GPIO47（仅 RP2350/Pico 2 新增，非 ADC）"],
          ["ADC_CS", "ADC_RESULT", "ADC_FCS", "ADC_FIFO", "ADC_DIV", "ADC_INTR"],
          ["adc_init()", "adc_gpio_init()", "adc_select_input()", "adc_read()", "adc_set_clkdiv()", "adc_set_temp_sensor_enabled()", "adc_fifo_setup()"],
          ["ADC 读数跳动（ADC_AVDD 去耦不足/输入阻抗高）", "ADC 输入超过 3.3V 损坏（两代均无 5V 耐压）", "读数为 0 或满量程（未 adc_gpio_init 或通道选择错）", "温度传感器读数未校准（仅相对温升参考）", "DMA/FIFO 溢出（未及时读 ADC_FIFO）", "跨代板级引脚差异（Pico 2 新增 GPIO40–47）未核对"],
          "两代 ADC 的 pico-sdk 2.1.x API 与 GPIO26–29 通道一致，迁移时主要核对板级引脚（Pico 2 新增 GPIO40–47）与 PICO_BOARD/PICO_PLATFORM 构建配置；ADC 参考均为 3.3V ADC_AVDD，输入不得超 3.3V；高阻分压加 100nF 并多次平均；温度传感器仅作相对温升参考。",
          _cmds(R2.SUB["rp2040-rp2350-cross"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    pwm=B("RP2040 8 个 PWM slice（16 通道）↔ RP2350 12 个 slice（24 通道）；同一 slice A/B 共享频率",
          ["GPIO0/GPIO1（PWM0A/0B，两代相同）", "GPIO2/GPIO3（PWM1A/1B，两代相同）", "GPIO6/GPIO7（PWM3A/3B，两代相同）", "GPIO14/GPIO15（PWM7A/7B，两代相同）", "GPIO16–GPIO21（PWM/SPI/UART 复用，两代按板级）", "GPIO40–GPIO47（仅 RP2350，PWM 映射按 Pico 2 引脚图）"],
          ["PWM_CH0_CSR", "PWM_CH0_DIV", "PWM_CH0_CC", "PWM_CH0_TOP", "PWM_EN", "PWM_INTR"],
          ["pwm_set_wrap()", "pwm_set_chan_level()", "pwm_set_enabled()", "pwm_set_clkdiv()", "pwm_set_gpio_level()", "pwm_init()", "pwm_set_polarity()", "pwm_clear_irq()"],
          ["PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）", "PWM 频率错（clk_sys 分频/wrap 计算错误）", "舵机抖动（50Hz 周期误差或 5V 供电不足）", "同一 slice A/B 共享频率导致配置冲突", "跨代 PWM slice 数量不同（8 vs 12）导致迁移后通道编号变化", "GPIO 与默认 I2C/SPI/UART 引脚冲突"],
          "RP2350 比 RP2040 多 4 个 PWM slice（12 vs 8，共 24 通道），两代 pico-sdk 2.1.x PWM API 相同但通道号/GPIO 映射与板级引脚图需重新核对；同一 slice A/B 共享频率与 wrap；迁移 Pico→Pico 2 时更新 PICO_BOARD=pico2 并检查新增 GPIO40–47；50Hz 舵机建议 wrap=20000-1 并匹配 DIV。",
          _cmds(R2.SUB["rp2040-rp2350-cross"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    power=B("RP2040（Pico）↔ RP2350（Pico 2）电源树：VBUS/VSYS→3V3→内核 1.1V；RP2350 增加 POWMAN 电源管理域",
            ["VBUS（USB 5V 输入，经二极管到 VSYS）", "VSYS（1.8–5.5V 系统输入，USB 5V 或电池/外部 5V）", "3V3（板载稳压输出，供 IO 与外设）", "3V3_EN（稳压器使能控制）", "GND/AGND（数字地/模拟地单点汇接）", "RUN（复位，低有效）"],
            ["CLOCKS_SLEEP_EN0", "CLOCKS_SLEEP_EN1", "RESETS_RESET", "WATCHDOG_CTRL", "PADS_BANK0_GPIOx", "POWMAN_*（仅 RP2350，按 TRM）"],
            ["sleep_ms()", "sleep_us()", "set_sys_clock_khz()", "watchdog_enable()", "watchdog_update()", "reset_block()", "unreset_block_wait()"],
            ["Brownout/复位（VSYS 跌落或电机/射频瞬态电流大）", "3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）", "VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意）", "3V3_EN 被拉低导致 3.3V 无输出", "低功耗电流偏高（GPIO 未 DORMANT/ISO、外设时钟未关）", "跨代低功耗寄存器差异（RP2350 的 POWMAN）未适配"],
            "两代板卡电源树相似：VBUS 经二极管到 VSYS，VSYS 1.8–5.5V 经板载稳压器得到 3V3，再产生内核 1.1V；外部给 VSYS 供电时避免 VBUS 倒灌；3V3 带载能力有限，舵机/电机/WS2812 独立供电并共地；RP2350 有 POWMAN 电源管理域（按 TRM 配置低功耗/唤醒），RP2040 用 CLOCKS_SLEEP_EN/PADS DORMANT 等配置。",
            _cmds(R2.SUB["rp2040-rp2350-cross"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    motor=B("RP2040/RP2350 跨代电机驱动：PWM0–7（16 通道）↔ PWM0–11（24 通道）或 PIO + 外置 H 桥/步进驱动器",
            ["GPIO0/GPIO1（PWM 输出到 H 桥）", "GPIO2/GPIO3（使能/方向或第二路 PWM）", "GPIO6/GPIO7（步进脉冲/方向或舵机）", "GPIO14/GPIO15（编码器 A/B 或限位输入）", "GPIO26/GPIO27（ADC0/ADC1 电流采样）", "GPIO40–GPIO47（仅 RP2350，按 Pico 2 引脚图使用）"],
            ["PWM_CH0_CSR", "PWM_CH0_CC", "PWM_CH0_TOP", "PWM_EN", "PIO0_CTRL", "ADC_RESULT", "POWMAN_*（仅 RP2350）"],
            ["pwm_set_wrap()", "pwm_set_chan_level()", "pwm_set_enabled()", "gpio_init()", "gpio_set_dir()", "gpio_put()", "pio_sm_put_blocking()", "adc_read()"],
            ["电机不转（H 桥使能/方向脚错或占空比为 0）", "H 桥发烫（无死区/续流或电机超流）", "板卡复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）", "编码器丢步（无上拉/抖动/PIO 配置错）", "跨代 PWM slice 数量/GPIO 映射不同导致迁移后无输出", "GPIO 与默认 I2C/SPI/UART 或新增 GPIO40–47 冲突"],
            "两代均可用 PWM 或 PIO 输出电机控制，功率级必须外置 H 桥/步进驱动器；电机 VM 与 3V3 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；迁移 Pico→Pico 2 时核对 PWM slice（8→12）、GPIO 映射（新增 40–47）与 PICO_BOARD=pico2；编码器可用 PIO/GPIO 中断；电流采样用 ADC0–ADC3。",
            _cmds(R2.SUB["rp2040-rp2350-cross"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    battery=B("RP2040/RP2350 跨代电池供电：VSYS（1.8–5.5V）接电池/充电保护模块，ADC0/ADC1 分压测压，低功耗配置跨代差异",
              ["GPIO26/ADC0（电池分压采样 A0）", "GPIO27/ADC1（NTC/电流采样 A1）", "VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）", "VBUS（USB 5V 输入，经二极管到 VSYS）", "3V3（板载稳压输出，供系统与外设）", "GND/AGND（数字地/模拟地单点汇接）"],
              ["ADC_CS", "ADC_RESULT", "ADC_FCS", "CLOCKS_SLEEP_EN0", "WATCHDOG_CTRL", "POWMAN_*（仅 RP2350）"],
              ["adc_init()", "adc_gpio_init()", "adc_select_input()", "adc_read()", "sleep_ms()", "watchdog_enable()", "watchdog_update()"],
              ["电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）", "充电模块发热/不充电（5V 不足、过放或保护板触发）", "板卡复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）", "过放损坏（无保护板或欠压保护未实现）", "USB 与电池同时接入倒灌/发热（缺电源路径管理）", "跨代低功耗配置差异导致续航/唤醒异常"],
              "单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；两代 VSYS 均为 1.8–5.5V，电池经保护板/充电模块接 VSYS；分压 100k/100k + 100nF 接 ADC0/ADC1；充电板/保护板按电池规格选型，避免 VBUS 与电池倒灌；RP2350 低功耗需配置 POWMAN（按 TRM），RP2040 用 CLOCKS_SLEEP_EN/PADS DORMANT。",
              _cmds(R2.SUB["rp2040-rp2350-cross"], "cmake -B build -DPICO_BOARD=pico2", "picotool info -a build/firmware.uf2")),
    adc_internal=True, dac=False, hrtim=False)


# ===================================================================== nRF52 / 53 / 54
NRF_ADC_APIS = ["nrfx_saadc_init()", "nrfx_saadc_channel_init()", "nrfx_saadc_simple_mode_set()", "nrfx_saadc_buffer_set()", "nrfx_saadc_sample()", "nrfx_saadc_uninit()", "nrf_saadc_int_enable()"]
NRF_PWM_APIS = ["nrfx_pwm_init()", "nrfx_pwm_simple_playback()", "nrfx_pwm_complex_playback()", "nrfx_pwm_stop()", "nrfx_pwm_uninit()", "nrf_pwm_set_mode()", "nrfx_gpiote_out_config()"]
NRF_PWR_APIS = ["nrf_power_system_off()", "nrf_power_dcdcen_set()", "nrf_power_dcdcenhv_set()", "nrf_power_mode_set()", "nrf_clock_lf_cfg_set()", "nrf_gpio_cfg_sense_input()", "nrf_power_resetreas_get()"]
NRF_MOTOR_APIS = ["nrfx_pwm_init()", "nrfx_pwm_simple_playback()", "nrfx_pwm_stop()", "nrfx_gpiote_out_config()", "nrf_drv_gpiote_out_set()", "nrf_gpio_cfg_output()", "nrf_saadc_...() (按 nrfx_saadc API)", "nrfx_qdec_init()"]
NRF_BATT_APIS = ["nrfx_saadc_init()", "nrfx_saadc_channel_init()", "nrfx_saadc_simple_mode_set()", "nrfx_saadc_buffer_set()", "nrfx_saadc_sample()", "nrf_power_system_off()", "nrf_gpio_cfg_sense_input()"]


def nrf_put(key, adc_inst, adc_pins, adc_regs, adc_note, pwm_inst, pwm_pins, pwm_regs, pwm_note, pwr_note, motor_note, batt_note, extra_regs=None, extra_pins=None):
    m = SUB[key]
    put(key,
        adc=B(adc_inst, adc_pins, adc_regs, NRF_ADC_APIS,
              ["SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）", "SAADC 饱和/削顶（增益与参考配置不匹配）", "nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）", "EasyDMA 缓冲未对齐/长度不足导致采样错误", "低功耗下 SAADC 时钟未就绪或未重新初始化", "输入引脚超过 VDD（不可高于 VDD+0.3V）"],
              adc_note, _cmds(m, "west build -b <board> -p always", "west flash")),
        pwm=B(pwm_inst, pwm_pins, pwm_regs, NRF_PWM_APIS,
              ["nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）", "PWM 无输出（引脚未配置或序列未加载）", "PWM 频率/占空比异常（top/分频/sequence 值计算错）", "EasyDMA sequence 缓冲被复用/覆盖导致波形错乱", "舵机抖动（50Hz 周期误差或供电不足）", "nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）"],
              pwm_note, _cmds(m, "west build -b <board> -p always", "west flash")),
        power=B(f"{m['label']} 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒",
                extra_pins or ["VDD（1.7–3.6V 主电源）", "VDDH（高压模式最高 5.5V，按型号）", "VSS/GND（地，去耦就近回流）", "DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）", "SW（DC-DC 电感引脚，按 PS 布局）", "P0.xx（GPIO 唤醒/SENSE 引脚）"],
                extra_regs or ["POWER_MODE", "POWER_SYSTEMOFF", "POWER_RESET", "POWER_RAMON", "CLOCK_HFCLKSTAT", "CLOCK_LFCLKSRC", "GPIO_PIN_CNF[n].SENSE"],
                NRF_PWR_APIS,
                ["系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）", "DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失）", "VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常", "LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准", "低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）", "去耦电容容值/ESR 不符导致射频/ADC 不稳定"],
                pwr_note, _cmds(m, "west build -b <board> -p always", "west flash")),
        motor=B(f"{m['label']} 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机",
                extra_pins or ["P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）", "P0.05/P0.06（使能/方向控制）", "P0.08/P0.09（编码器 A/B 输入）", "P0.10（限位/急停输入）", "AIN0/AIN1（ADC 电流采样，按型号引脚）", "VDD/GND（3.3V 逻辑与共地）"],
                ["PWM_ENABLE", "PWM_MODE", "PWM_PRESCALER", "PWM_COUNTERTOP", "PWM_SEQ0_PTR", "PWM_SEQ0_LEN", "GPIOTE_CONFIG[0]", "PPI_CHEN", "SAADC_ENABLE"],
                NRF_MOTOR_APIS[:7] + ["nrfx_ppi_channel_alloc()", "nrfx_ppi_channel_enable()"],
                ["电机不转（H 桥使能/方向错或 PWM sequence 为 0）", "H 桥发烫（无死区/续流或电机超流）", "系统复位/Brownout（电机启动电流拉低 VDD）", "编码器丢步（无上拉/抖动或 QDEC 配置错）", "PWM EasyDMA 序列缓冲被覆盖导致波形乱", "nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）"],
                motor_note, _cmds(m, "west build -b <board> -p always", "west flash")),
        battery=B(f"{m['label']} 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗",
                  ["AIN0/AIN1（SAADC 电池分压采样，按型号引脚）", "VDD（1.7–3.6V 主电源，接稳压/充电输出）", "VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）", "VSS/GND（地，去耦就近回流）", "P0.xx（充电状态/使能 GPIO，按板级）", "电池 B+/B-、保护板 P+/P- 与充电板接线点"],
                  ["SAADC_ENABLE", "SAADC_CH[0].CONFIG", "SAADC_CH[0].PSELP", "SAADC_CH[0].PSELN", "SAADC_SAMPLE", "SAADC_RESULT", "POWER_SYSTEMOFF", "POWER_MODE"],
                  NRF_BATT_APIS,
                  ["电池电压读数偏差（分压电阻/增益/参考配置错）", "充电板发热/不充电（5V 不足/过放/保护板触发）", "Brownout/复位（电池内阻大时射频发射跌落）", "过放损坏（无保护板或欠压阈值未实现）", "VDDH 高压模式与锂电池直连配置错误", "系统 OFF 续航短（外设/GPIO 漏电或未断调试器）"],
                  batt_note, _cmds(m, "west build -b <board> -p always", "west flash")),
        adc_internal=True, dac=False, hrtim=False)


nrf_put("nrf52",
        "SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）",
        ["AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表）", "AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）", "VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）", "VSS/GND（模拟地就近回流）", "P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）", "NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用）"],
        ["SAADC_ENABLE", "SAADC_CH[0].CONFIG", "SAADC_CH[0].PSELP", "SAADC_CH[0].PSELN", "SAADC_CH[0].LIMIT", "SAADC_SAMPLE", "SAADC_RESULT"],
        "nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部；输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V；使用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 配置采样时间；NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能。",
        "PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI",
        ["P0.02/P0.03/P0.04/P0.05（PWM 输出常用）", "P0.06/P0.07/P0.08（舵机/电机控制备用）", "P0.13–P0.16（LED/按键常用，按板级）", "P0.17–P0.20（PWM/SPI 复用）", "P0.22–P0.25（PWM/UART 复用）", "VDD/GND（3.3V 逻辑与共地）"],
        ["PWM_ENABLE", "PWM_MODE", "PWM_PRESCALER", "PWM_COUNTERTOP", "PWM_SEQ0_PTR", "PWM_SEQ0_LEN", "PWM_PSEL.OUT[0]", "GPIOTE_CONFIG[0]"],
        "nRF52 的 PWM 外设每实例 4 通道（通道数/实例数按型号：nRF52832 3 个实例，nRF52840 4 个），通过 EasyDMA 从 RAM 读 sequence；频率 = 16MHz / (2^PRESCALER × (COUNTERTOP+1))，占空比 = 比较值/COUNTERTOP；PWM 输出可配合 GPIOTE/PPI 同步采样；50Hz 舵机注意 COUNTERTOP 精度与供电；nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 确认）。",
        "nRF52 典型 VDD 1.7–3.6V；nRF52840 支持 VDDH 高压模式（最高 5.5V）与 REG0/REG1 DC-DC，需按参考设计接 DEC1–DEC6 去耦电容与 DC-DC 电感（L1/L2 按 PS）；PCB 天线/匹配网络与电源布局影响射频；低功耗用 System OFF、RAM 保持与 GPIO SENSE 唤醒；调试器（SWD）不拔会增加漏电。",
        "nRF52 用 PWM + 外置 H 桥/舵机，PWM 实例 4 通道（实例数按型号），可用 GPIOTE/PPI 硬件联动；编码器可用 QDEC 外设或 GPIO 中断；电流采样用 SAADC 与 PWM/定时器同步；nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 配置），电机功率级必须外置驱动器；电机 VM 与 VDD 分开供电并共地，感性负载续流，避免电机噪声干扰 2.4GHz 射频（天线与走线隔离）。",
        "nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估；锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V）；SAADC 分压测电池（100k/100k + 100nF），增益/参考按 PS 配置；系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒；充电板/保护板按电池规格选型。",
        extra_pins=["VDD（1.7–3.6V 主电源）", "VDDH（nRF52840 高压模式最高 5.5V）", "VSS/GND（地，去耦就近回流）", "DEC1–DEC6（稳压器去耦电容，按参考设计）", "SW/DCC（DC-DC 电感引脚，按参考设计）", "P0.xx（GPIO 唤醒/SENSE 引脚）"],
        extra_regs=["POWER_MODE", "POWER_SYSTEMOFF", "POWER_RESET", "POWER_RAMON", "CLOCK_HFCLKSTAT", "CLOCK_LFCLKSRC", "POWER_DCDCEN", "POWER_DCDCHV"])

nrf_put("nrf53",
        "SAADC（应用核，8 通道，12 位，按 nRF5340 PS 配置；网络核以定时/射频为主）",
        ["AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表）", "AIN0/AIN1（电池分压/电流采样常用）", "VDD/AVDD（应用核电源，去耦按参考设计）", "VSS/GND（模拟地就近回流）", "P0.xx（GPIO 复用为模拟输入需关闭上下拉）", "网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC）"],
        ["SAADC_ENABLE", "SAADC_CH[0].CONFIG", "SAADC_CH[0].PSELP", "SAADC_CH[0].PSELN", "SAADC_CH[0].LIMIT", "SAADC_SAMPLE", "SAADC_RESULT"],
        "nRF5340 为双核（应用核 Cortex-M33 128MHz + 网络核 Cortex-M33 64MHz）：SAADC/PWM 等应用外设属应用核，网络核通过 IPC/DPPIC 协作；SAADC 12 位、8 通道（按 PS），增益/参考/输入范围按 nRF5340 PS 计算；模拟输入不得超 VDD+0.3V；使用 nrfx_saadc（NCS 应用核）并注意 TrustZone 安全属性与 IPC 资源。",
        "PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）",
        ["P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用）", "P0.06/P0.07/P0.08（舵机/电机控制备用）", "P0.13–P0.16（LED/按键常用，按板级）", "P0.17–P0.20（PWM/SPI 复用）", "P0.22–P0.25（PWM/UART 复用）", "VDD/GND（3.3V 逻辑与共地）"],
        ["PWM_ENABLE", "PWM_MODE", "PWM_PRESCALER", "PWM_COUNTERTOP", "PWM_SEQ0_PTR", "PWM_SEQ0_LEN", "PWM_PSEL.OUT[0]", "DPPIC_CHEN"],
        "nRF5340 应用核的 PWM 实例与 nRF52 类似（PWM0–PWM3，每实例 4 通道，按 PS），但跨核外设同步通过 DPPIC 而非本地 PPI；频率 = 16MHz / (2^PRESCALER × (COUNTERTOP+1))；应用核与网络核 GPIO 归属不同，引脚分配必须按 nRF5340 PS 的 GPIO 归属表；PWM 序列缓冲位于应用核 RAM，注意缓存/对齐；50Hz 舵机按 COUNTERTOP 计算。",
        "nRF5340 有多电源域：VDD 主电源（1.7–3.6V）、VDDH 高压模式（最高 5.5V）、应用核/网络核电源与 REG0/REG1 DC-DC；参考设计需按 PS 接 DEC 电容与 DC-DC 电感；双核功耗需分别评估（网络核可独立低功耗/系统 OFF 策略按 NCS 配置）；GPIO 唤醒/SENSE 与 DPPIC 配置按核归属；天线匹配与布局影响射频。",
        "nRF5340 电机/执行器由应用核 PWM + 外置 H 桥/舵机驱动，通道数/实例按 PS；应用核与网络核通过 IPC/DPPIC 协作（如网络核事件触发应用核动作）；编码器可用应用核 GPIO 中断或 QDEC（按型号支持）；电流采样用应用核 SAADC 与定时/PWM 同步；电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束。",
        "nRF5340 电池供电：VDD 1.7–3.6V 或 VDDH 高压模式最高 5.5V（可接锂电池经保护板），DC-DC 配置按 PS；SAADC（应用核）分压测压 100k/100k + 100nF；低功耗需同时配置应用核与网络核电源模式（NCS 电源管理），System OFF/唤醒源（GPIO SENSE/RTC/NFC 按型号）在应用核侧配置；充电板/保护板按电池规格选型。")

nrf_put("nrf54",
        "ADC/SAADC（nRF54L/H 系列，实例与通道按对应 PS；nrfx_saadc/NCS v3.0.x 驱动）",
        ["AIN0–AINx（nRF54L/H P0.xx/P1.xx 引脚，按对应 PS 表）", "AIN0/AIN1（电池分压/电流采样常用）", "VDD/AVDD（模拟电源，去耦按参考设计）", "VSS/GND（模拟地就近回流）", "P0.xx/P1.xx（GPIO 复用模拟输入需关闭上下拉）", "nRF54L 低功耗域 GPIO/外设引脚（按 PS）"],
        ["SAADC_ENABLE（按对应 PS 核对实例名）", "SAADC_CH[n].CONFIG", "SAADC_CH[n].PSELP", "SAADC_CH[n].PSELN", "SAADC_SAMPLE", "SAADC_RESULT"],
        "nRF54 系列（nRF54L15/nRF54H20 等）外设实例编号与寄存器布局按对应 Product Specification 核对（新系列以 PS 为准）；ADC/SAADC 通道、分辨率、增益与参考配置使用 NCS v3.0.x/nrfx_saadc 驱动并按 PS 验证；输入不得超 VDD+0.3V；低功耗域与 CPU 域外设/引脚归属不同，需按 PS 分配；nRF54L 可用 GPIO 低功耗唤醒与 GRTC 定时。",
        "PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；每实例通道数按 PS）",
        ["P0.xx（PWM 输出，nRF54L 常用引脚按 PS）", "P1.xx（nRF54L 扩展 GPIO，按 PS 与板级）", "P0.xx/P1.xx（舵机/电机控制备用）", "P0.xx（LED/按键常用，按板级）", "P0.xx/P1.xx（PWM/SPI/UART 复用）", "VDD/GND（3.3V 逻辑与共地）"],
        ["PWM20_ENABLE（按 PS 核对实例）", "PWM20_MODE", "PWM20_PRESCALER", "PWM20_COUNTERTOP", "PWM20_SEQ0_PTR", "PWM20_SEQ0_LEN", "PWM20_PSEL.OUT[0]", "DPPIC_CHEN"],
        "nRF54 系列的 PWM 实例采用新编号（如 nRF54L 的 PWM20/21/22 等，按对应 PS），不要直接套用 nRF52 的 PWM0–3 寄存器地址；频率计算与 sequence/EasyDMA 机制类似（按 PS 公式），nRF54L 使用 DPPIC 代替 PPI 进行外设联动；nRF54L15 引脚分布在 P0/P1 端口，按 PS 与板级引脚图分配；50Hz 舵机按 COUNTERTOP 计算。",
        "nRF54 系列电源：VDD（1.8–3.6V 按 PS）、nRF54L 支持高压/稳压模式与多电源域（按 PS），nRF54H 多核/多电源域更复杂；DEC 去耦电容与 DC-DC 电感按对应参考设计；低功耗用 GRTC 定时唤醒、System OFF 与 GPIO 唤醒；nRF54L 的电源管理寄存器为新一代布局，勿套用 nRF52 POWER_* 地址；调试器与未用外设会影响低功耗电流。",
        "nRF54 电机/执行器由 PWM 实例（PWM20 等，按 PS）+ 外置 H 桥/舵机驱动，引脚经 GPIOTE/DPPIC 与 PWM 联动；ENC/QDEC 等编码器外设按 PS 支持情况使用，否则用 GPIO 中断；电流采样用 ADC/SAADC 与定时器/PWM 同步；电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束；NCS v3.0.x 设备树按板级配置。",
        "nRF54 电池供电：VDD 1.8–3.6V（按 PS），锂电池经保护板/稳压或高压模式（按型号 PS）接 VDD；ADC/SAADC 分压测压 100k/100k + 100nF；低功耗用 GRTC 定时唤醒与 System OFF，注意 nRF54L/H 电源域与寄存器为新布局（按对应 PS）；充电/保护板按电池规格选型；调试器未断会显著增加静态电流。")

nrf_put("nrf-cross",
        "nRF52（SAADC 12 位 8 通道）↔ nRF53（应用核 SAADC）↔ nRF54（新 ADC/SAADC 实例，按 PS）",
        ["AIN0–AIN7（nRF52/nRF53 应用核 P0.xx；nRF54 按 PS 的 P0/P1 引脚）", "AIN0/AIN1（电池分压/电流采样常用）", "VDD/AVDD（模拟电源，去耦按参考设计）", "VSS/GND（模拟地就近回流）", "P0.xx（GPIO 复用模拟输入需关闭上下拉）", "网络核/低功耗域引脚（nRF53 网络核、nRF54 低功耗域按 PS 归属）"],
        ["SAADC_ENABLE", "SAADC_CH[0].CONFIG", "SAADC_CH[0].PSELP", "SAADC_CH[0].PSELN", "SAADC_SAMPLE", "SAADC_RESULT"],
        "nRF52/53/54 跨系列 ADC/SAADC：nRF52 为 SAADC 12 位 8 通道；nRF53 为应用核 SAADC（网络核不含）；nRF54 为新系列 ADC/SAADC 实例（寄存器与实例名按对应 PS）；三者 API 在 NCS v3.0.x 下以 nrfx_saadc 为主但有差异；输入均不得超 VDD+0.3V；迁移时核对引脚归属、增益/参考公式、DMA 缓冲与低功耗域时钟。",
        "PWM 实例跨代：nRF52 为 PWM0–3（按型号）、nRF53 应用核 PWM0–3、nRF54 为新编号 PWM20/21/22 等（按 PS）；均用 EasyDMA sequence",
        ["P0.xx（nRF52/53 与 nRF54 常用 PWM 输出，按 PS/板级）", "P1.xx（nRF54L 扩展 GPIO，按 PS）", "P0.xx（舵机/电机控制备用）", "P0.xx（LED/按键常用）", "P0.xx/P1.xx（PWM/SPI/UART 复用）", "VDD/GND（3.3V 逻辑与共地）"],
        ["PWM_ENABLE", "PWM_MODE", "PWM_PRESCALER", "PWM_COUNTERTOP", "PWM_SEQ0_PTR", "PWM_SEQ0_LEN", "PWM_PSEL.OUT[0]", "DPPIC_CHEN"],
        "跨代 PWM 差异：nRF52 用 PPI + GPIOTE，nRF53/nRF54 用 DPPIC（nRF54 的 PWM 实例编号为 PWM20/21/22 等，按 PS）；频率公式与 EasyDMA sequence 机制类似但寄存器名/实例号不同；迁移时先用 NCS v3.0.x 设备树/pinctrl 配置引脚，再按 PS 配置 PWM 实例与 sequence；50Hz 舵机与电机 PWM 的 COUNTERTOP/PRESCALER 按目标时钟重算。",
        "跨代电源：nRF52（VDD 1.7–3.6V，nRF52840 支持 VDDH 最高 5.5V）↔ nRF53（VDD/VDDH + 双核电源域）↔ nRF54（新电源域/GRTC，按 PS）；均需按参考设计接 DEC 电容与 DC-DC 电感；低功耗唤醒从 GPIO SENSE/PPI 演进到 DPPIC/GRTC；迁移时重写电源管理初始化与唤醒源配置，并分别测量各核/各域静态电流。",
        "跨代电机驱动：nRF52/nRF53 应用核/nRF54 均用 PWM 实例 + 外置 H 桥/舵机，nRF52 用 PPI，nRF53/nRF54 用 DPPIC 做硬件联动；编码器可用 QDEC（按型号支持）或 GPIO 中断；电流采样用 SAADC/ADC 与 PWM/定时器同步；迁移时重算 PWM 频率/占空比序列、重配引脚归属（nRF54 有 P1 端口），并保持电机 VM 与 VDD 分开供电共地与感性负载续流。",
        "跨代电池供电：nRF52（VDD 1.7–3.6V，nRF52840 VDDH 最高 5.5V）↔ nRF53（VDD/VDDH 双核电源域）↔ nRF54（新电源域，按 PS）；电池分压 100k/100k + 100nF 接 ADC/SAADC 通道；低功耗从 System OFF + GPIO SENSE 到 GRTC 定时/多核电源管理，迁移需重写低功耗初始化与唤醒源并实测静态电流；充电/保护板按电池规格选型。")


# ===================================================================== AVR / ATmega
def avr_put(key, adc_inst, adc_pins, adc_regs, adc_note, pwm_inst, pwm_pins, pwm_regs, pwm_note, pwr_note, motor_note, batt_note, cmds_extra=None):
    m = SUB[key]
    put(key,
        adc=B(adc_inst, adc_pins, adc_regs,
              ["ADC 初始化/转换启动（ADEN、ADSC）", "ADC 读取结果并清 ADIF（ADCH:ADCL）", "ADC 参考电压与通道选择（REFS/ADMUX）", "ADC 预分频与自动触发配置", "ADC 休眠/降噪模式（ADC Noise Reduction）", "ADC 校准/线性化（软件）"],
              ["ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）", "ADMUX 参考电压选择错误导致读数偏差", "ADC 时钟预分频过低/过高导致精度下降或转换未完成", "未先读 ADCL 再读 ADCH 导致结果锁存错误", "模拟引脚输入超过 VCC/AREF 损坏", "ADC 中断标志 ADIF 未清导致重复进中断"],
              adc_note, _cmds(m, *(cmds_extra or []))),
        pwm=B(pwm_inst, pwm_pins, pwm_regs,
              ["TCCR/OCR 配置 PWM 模式", "设置 TOP/OCR 计算频率与占空比", "使能/关闭 PWM 输出引脚（COMn 位）", "读取 TCNT 做周期/测速", "定时器中断（TOIE/OCIE）配置", "预分频器配置（CS 位）"],
              ["PWM 无输出（COM 位未设或 DDR 方向未输出）", "PWM 频率不对（WGM 模式/预分频/TOP 计算错）", "舵机抖动（50Hz 定时器精度/供电不足）", "Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）", "比较匹配标志未清导致中断重复/丢失", "PWM 占空比 0%/100% 边界处理错误"],
              pwm_note, _cmds(m, *(cmds_extra or []))),
        power=B(f"{m['label']} 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测",
                ["VCC（2.7–5.5V 按型号，5V 典型）", "GND（数字/模拟地单点汇接）", "AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）", "AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）", "RESET（10k 上拉到 VCC，可加 100nF 对地）", "XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）"],
                ["MCUCR", "SMCR", "PRR0/PRR1", "WDTCSR", "BODCR（按型号）", "ADCSRA"],
                ["set_sleep_mode()", "sleep_enable()", "sleep_cpu()", "sleep_disable()", "power_all_disable()", "power_all_enable()", "wdt_enable()", "wdt_reset()"],
                ["Brownout/复位（电源跌落或电机/继电器瞬态电流大）", "AVCC/AREF 去耦不足导致 ADC 噪声大", "睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）", "看门狗复位（未喂狗或熔丝使能 WDTON）", "5V 与 3.3V 模块混接损坏/电平不匹配", "复位引脚被外部强拉或电容过大导致无法启动"],
                pwr_note, _cmds(m, *(cmds_extra or []))),
        motor=B(f"{m['label']} 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）",
                ["PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）", "方向/使能 GPIO（H 桥 IN1/IN2/EN）", "编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）", "限位/急停输入（上拉 + 去抖）", "ADC 电流采样引脚（如 A0）", "VCC/5V/GND（逻辑与电机电源共地）"],
                ["TCCR0A", "TCCR0B", "OCR0A", "OCR0B", "TCCR1A", "TCCR1B", "OCR1A", "OCR1B", "DDRB", "PORTB"],
                ["analogWrite()", "digitalWrite()", "digitalRead()", "attachInterrupt()", "analogRead()", "millis()", "delayMicroseconds()"],
                ["电机不转（H 桥使能/方向错或 PWM 占空比为 0）", "H 桥/三极管发烫（无续流二极管/死区或电流超限）", "MCU 复位（电机启动电流拉低 5V 或共地不良）", "编码器丢步（无上拉/抖动/中断未清）", "Timer0 PWM 影响 delay()/millis() 定时", "GPIO 直接驱动电机/继电器导致过流损坏"],
                motor_note, _cmds(m, *(cmds_extra or []))),
        battery=B(f"{m['label']} 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样",
                  ["ADC 通道引脚（如 A0，电池分压采样）", "AREF/AVCC（参考与模拟电源，加 100nF）", "VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）", "GND（数字/模拟地单点汇接）", "RESET（复位与下载）", "电池 B+/B-、保护板 P+/P- 与充电板接线点"],
                  ["ADMUX", "ADCSRA", "ADCL", "ADCH", "MCUCR", "SMCR"],
                  ["analogRead()", "analogReference()", "set_sleep_mode()", "sleep_mode()", "wdt_enable()", "wdt_reset()"],
                  ["电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）", "充电板发热/不充电（5V 输入不足、过放或保护板触发）", "MCU 复位（电池内阻大或 Boost 输出跌落）", "过放损坏（无保护板或欠压阈值未实现）", "睡眠电流偏高（ADC/看门狗/引脚未关）", "5V 系统与 3.3V 模块电平/电源不匹配"],
                  batt_note, _cmds(m, *(cmds_extra or []))),
        adc_internal=True, dac=False, hrtim=False)


avr_put("atmega328p",
        "ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；参考可选 AVCC、内部 1.1V 或 AREF",
        ["A0/PC0（ADC0）", "A1/PC1（ADC1，光敏/电池分压常用）", "A2/PC2（ADC2）", "A3/PC3（ADC3）", "A4/PC4（ADC4，I2C SDA 复用）", "A5/PC5（ADC5，I2C SCL 复用）"],
        ["ADMUX", "ADCSRA", "ADCL", "ADCH", "DIDR0", "ADCSRB"],
        "ATmega328P 的 ADC 为 10 位、6 通道（A0–A5，封装不同可能多 2 个通道），参考可选 AVCC/内部 1.1V/AREF；AVCC 必须接 VCC 并加 100nF+10uF（即使不用 ADC 也建议接），AREF 加 100nF 对地；输入范围 0–VCC（5V 典型）；ADC 时钟建议 50–200kHz（16MHz 用 128 分频）；高阻信号源先读一次丢弃或加 100nF；A4/A5 与 I2C 复用。",
        "Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；Timer1 16 位可做舵机 50Hz 精确 PWM",
        ["D3（PD3/OC2B，Timer2 PWM）", "D5（PD5/OC0B，Timer0 PWM）", "D6（PD6/OC0A，Timer0 PWM）", "D9（PB1/OC1A，Timer1 PWM）", "D10（PB2/OC1B，Timer1 PWM）", "D11（PB3/OC2A，Timer2 PWM）"],
        ["TCCR0A", "TCCR0B", "OCR0A", "OCR0B", "TCCR1A", "TCCR1B", "OCR1A", "OCR1B", "TCCR2A", "TCCR2B"],
        "ATmega328P 有 Timer0（8 位，D5/D6）、Timer1（16 位，D9/D10，可设 50Hz 舵机）、Timer2（8 位，D3/D11）；Arduino 的 analogWrite 使用 Timer0/1/2，改 Timer0 会影响 millis()/delay()；Timer1 16 位可配置 WGM/ICR1 得到 50Hz 舵机 PWM；PWM 频率 = F_CPU / (N × (1+TOP))；引脚 PA/PB/PD 与 Arduino 编号对照按 Uno 引脚图。",
        "ATmega328P（Arduino Uno）5V 单电源（2.7–5.5V 按型号），VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉；低功耗可用 idle/power-down + 关闭 ADC/定时器/看门狗，BOD 熔丝与看门狗按需配置；USB 5V 与外部电源切换注意防倒灌；未用引脚配置为输入上拉或输出低电平以降低漏电。",
        "ATmega328P 用 Timer PWM（D3/D5/D6/D9/D10/D11）+ 外置 H 桥（L298N/TB6612/DRV8833）或三极管/MOSFET 驱动；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管；编码器接 D2/D3 外部中断或 PCINT；电流采样用 A0–A5；切勿用 GPIO 直接驱动电机/继电器。",
        "ATmega328P 板卡 5V 供电：单节 3.7V 锂电池需 Boost 升压到 5V 或改用 3.3V/8MHz 版本；电池电压分压（100k/100k + 100nF）接 A1，ADC 参考用 AVCC 或内部 1.1V（分压后需匹配量程）；充电板（TP4056）与保护板按电池规格选型；低功耗用 power-down + 关 ADC/定时器/看门狗，睡眠电流可到微安级（按 DS）。")

avr_put("atmega2560",
        "ADC0–ADC15（A0–A15，PF0–PF7、PK0–PK7），10 位 SAR；参考可选 AVCC/内部 1.1V/AREF",
        ["A0/PF0（ADC0）", "A1/PF1（ADC1，电池/光敏采样常用）", "A8/PK0（ADC8）", "A9/PK1（ADC9）", "A13/PK5（ADC13）", "A15/PK7（ADC15）"],
        ["ADMUX", "ADCSRA", "ADCL", "ADCH", "DIDR0", "DIDR2", "ADCSRB"],
        "ATmega2560 的 ADC 为 10 位、16 通道（A0–A15），分布在 PF0–PF7 与 PK0–PK7；参考可选 AVCC/内部 1.1V/AREF，AVCC 接 VCC 并加 100nF+10uF，AREF 加 100nF；ADC 时钟建议 50–200kHz（16MHz 用 128 分频）；高阻源加 100nF 或先丢弃首次读数；DIDR0/DIDR2 可关闭对应引脚数字输入降低噪声。",
        "Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；Timer1/3/4/5 为 16 位，适合舵机/电机",
        ["D2（PE4/OC3B）", "D3（PE5/OC3C）", "D4（PG5/OC0B）", "D5（PE3/OC3A）", "D6（PH3/OC4A）", "D7（PH4/OC4B）", "D8（PH5/OC4C）", "D9（PH6/OC2B）", "D10（PB4/OC2A）", "D11（PB5/OC1A）", "D12（PB6/OC1B）", "D13（PB7/OC0A）"],
        ["TCCR0A", "TCCR0B", "TCCR1A", "TCCR1B", "OCR1A", "ICR1", "TCCR3A", "TCCR4A", "TCCR5A"],
        "ATmega2560 有 Timer0–Timer5，共 15 路 PWM（D2–D13 与 D44–D46），Timer1/3/4/5 为 16 位可做 50Hz 舵机/电机 PWM；Timer0 影响 millis()/delay()；PWM 频率 = F_CPU / (N × (1+TOP))；多路电机控制可用 Timer1/3/4/5 的 A/B/C 通道；引脚与 Arduino Mega 编号对照按板级引脚图。",
        "ATmega2560（Arduino Mega 2560）5V 单电源，VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉；低功耗可用 idle/power-down + 关闭 ADC/定时器/看门狗；USB/外部 5V 供电切换防倒灌；板载 3.3V LDO 电流有限，勿给大电流外设供电；未用引脚确定电平降低漏电。",
        "ATmega2560 用 Timer1/3/4/5 的 16 位 PWM 输出到多路 H 桥/电机驱动器（L298N/TB6612/DRV8833/BTS7960）；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器可用外部中断（D2/D3/D18–D21）或 PCINT；多路电流采样用 A0–A15；大电流电机建议用光耦/隔离驱动。",
        "ATmega2560 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V 或使用 3.3V/8MHz 版本；电池分压（100k/100k + 100nF）接 A1，ADC 参考 AVCC 或内部 1.1V；充电板/保护板按电池规格选型；低功耗用 power-down + 关 ADC/定时器/看门狗，注意板载 USB 转串口芯片与 LDO 静态电流；多节电池需 BMS 均衡。")

avr_put("atmega32u4",
        "ADC0–ADC12（PF0–PF1、PF4–PF7、PK0–PK4 等，按封装），10 位 SAR；参考可选 AVCC/内部 1.1V/AREF",
        ["A0/PF7（ADC7）", "A1/PF6（ADC6）", "A2/PF5（ADC5）", "A3/PF4（ADC4）", "A4/PF1（ADC1，I2C SDA 复用）", "A5/PF0（ADC0，I2C SCL 复用）"],
        ["ADMUX", "ADCSRA", "ADCL", "ADCH", "DIDR0", "ADCSRB"],
        "ATmega32U4 的 ADC 为 10 位、最多 13 通道（ADC0–ADC12，按封装），A4/A5 与 I2C 复用，ADC6/ADC7 部分封装仅作模拟输入；参考可选 AVCC/内部 1.1V/AREF，AVCC 加 100nF+10uF，AREF 加 100nF；5V 系统输入范围 0–5V；ADC 时钟建议 50–200kHz（16MHz 用 128 分频）；USB 运行时注意 ADC 噪声与地回流。",
        "Timer0/Timer1/Timer3/Timer4 共 7 路 PWM（Timer4 为 10 位高速 PWM，常用于 USB 音频/舵机）",
        ["D3（PD0/OC0B，Timer0）", "D5（PC6/OC3A，Timer3）", "D6（PD7/OC4D，Timer4）", "D9（PB5/OC1A，Timer1）", "D10（PB6/OC1B，Timer1）", "D11（PB7/OC0A，Timer0）", "D13（PC7/OC4A，Timer4/板载 LED）"],
        ["TCCR0A", "TCCR0B", "TCCR1A", "TCCR1B", "OCR1A", "TCCR3A", "TCCR4A", "TCCR4B", "OCR4A"],
        "ATmega32U4 的 Timer0（8 位）、Timer1（16 位）、Timer3（16 位）、Timer4（10 位高速 PWM）；Timer4 常用于 50Hz 舵机或高速 PWM，但会影响 USB 音频/某些库；PWM 频率 = F_CPU / (N × (1+TOP))；引脚与 Arduino Leonardo/Micro 编号对照按板级引脚图；D13 与板载 LED/SPI SCK 复用。",
        "ATmega32U4（Leonardo/Micro）5V 单电源，VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉；USB 接口与 5V 供电共存时注意防倒灌/自恢复保险丝；低功耗可用 idle/power-down + 关 ADC/定时器/看门狗/USB；USB 唤醒与睡眠配置按 DS；未用引脚确定电平降低漏电。",
        "ATmega32U4 用 Timer1/Timer3/Timer4 PWM 驱动外置 H 桥/舵机；Timer4 为 10 位高速 PWM 可做更细占空比；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器可用外部中断（D0/D1/D2/D3/D7 等）或 PCINT；电流采样用 A0–A5；USB 通信时注意电机噪声干扰与地线布局。",
        "ATmega32U4 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V；电池分压（100k/100k + 100nF）接 A1，ADC 参考 AVCC 或内部 1.1V；充电板/保护板按电池规格选型；低功耗用 power-down + 关 ADC/定时器/USB/看门狗；板载 USB 与 LDO 有静态电流，USB 供电与电池切换需防倒灌；多节电池需 BMS 均衡。")

avr_put("attiny",
        "ATtiny25/45/85：ADC0–ADC3（PB5/PB2/PB4/PB3），10 位 SAR；ATtiny 0/1/2 系列：ADC0–ADC11（按型号）；参考可选 VCC/内部 1.1V/AREF",
        ["ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3", "ATtiny85：AREF/PB0（外部参考/普通 IO）", "ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表）", "VCC/AVCC（2.7–5.5V 按型号，去耦 100nF）", "GND（地，模拟地就近回流）", "RESET/PB5（ATtiny85 复用为 ADC0，需 fuse 配置）"],
        ["ADMUX", "ADCSRA", "ADCL", "ADCH", "ADCSRB", "DIDR0"],
        "ATtiny 系列差异大：ATtiny85 为 10 位 ADC、4 通道（ADC0/ADC1/ADC2/ADC3 分别在 PB5/PB2/PB4/PB3），无硬件 UART/SPI（USI 可用）；ATtiny1616 等 tinyAVR 0/1 系列有 ADC0–11、TCA/TCD 定时器与更完整外设；ATtiny85 的 RESET 与 ADC0 复用，作 ADC 时需配置 RSTDISBL 熔丝（慎用，会失去 ISP 复位）；参考可选 VCC/内部 1.1V/AREF，AVCC 加 100nF。",
        "ATtiny85：Timer0（8 位，PB0/PB1 两路 PWM）、Timer1（8 位，PB1/PB4 两路 PWM 或高速 PWM）；tinyAVR 0/1：TCA0/TCD0/TCD1 多路 PWM",
        ["ATtiny85：PB0（OC0A/MOSI/AREF）", "ATtiny85：PB1（OC0B/OC1A/DO）", "ATtiny85：PB4（OC1B/ADC2/SCK）", "ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表）", "ATtiny1616：PB0–PB5（PWM/ADC 复用，按 DS 表）", "VCC/GND（3.3V/5V 与共地）"],
        ["TCCR0A", "TCCR0B", "OCR0A", "OCR0B", "TCCR1", "GTCCR", "OCR1A", "OCR1B", "TCA0_CLKSEL（tinyAVR 0/1）"],
        "ATtiny85 有 Timer0（8 位，PB0/PB1）与 Timer1（8 位，PB1/PB4，可高速 PWM）；ATtiny1616 等 tinyAVR 0/1 系列用 TCA0/TCD0/TCD1，寄存器命名不同（TCA0_CLKSEL/TCA0_PER 等）；PWM 频率 = F_CPU / (N × (1+TOP))；ATtiny85 引脚少，PWM 引脚常与 ISP/ADC 复用，需在熔丝与引脚规划中权衡；低功耗注意时钟预分频与未用外设关闭。",
        "ATtiny 典型 1.8/2.7–5.5V（按型号），去耦 100nF 就近 VCC-GND；ATtiny85 8 引脚，VCC/GND/RESET/PB0–PB4；内部 RC 振荡器可省晶振但精度有限（舵机/串口建议校准或外部晶振）；低功耗用 idle/power-down + 关 ADC/定时器/看门狗，ATtiny85 睡眠电流可到亚微安级（按 DS）；烧录用 ISP（SPI 引脚 PB0/PB1/PB2/RESET）或 UPDI（tinyAVR 0/1）。",
        "ATtiny 用 Timer0/Timer1 PWM（ATtiny85 仅 PB0/PB1/PB4）或 tinyAVR 0/1 的 TCA/TCD + 外置 H 桥/三极管驱动小电机/舵机；电机 VM 与 VCC 分开并共地，感性负载加续流二极管；编码器用 PCINT/外部中断；电流采样用 ADC 通道（ATtiny85 仅 ADC0–3，与 ISP 引脚复用需规划）；GPIO 驱动能力有限，必须外置驱动。",
        "ATtiny 电池供电：纽扣电池/2×AA（3V）或单节锂电 3.7V 直接供 ATtiny85（1.8–5.5V 宽压）；电池分压（如 100k/100k + 100nF）接 ADC 通道（注意 ATtiny85 ADC0 与 RESET 复用）；低功耗用 power-down + 关 ADC/定时器/看门狗 + 关闭 BOD，睡眠电流可到微安/亚微安级；充电/保护板按电池规格选型；tinyAVR 0/1 需 UPDI 下载。")

avr_put("avr-other",
        "其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）",
        ["ATmega1284P：PA0–PA7（ADC0–ADC7）", "ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表）", "AVCC/AREF（模拟电源与参考，加 100nF）", "VCC/GND（5V/3.3V 按型号，去耦 100nF）", "外部基准/内部 1.1V 参考引脚（按型号）", "模拟输入保护电阻/滤波电容网络"],
        ["ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH", "ATmega4809：ADC0.MUXPOS", "ATmega4809：ADC0.COMMAND", "ATmega4809：ADC0.RES", "ATmega4809：ADC0.CTRLA/CTRLB", "DIDR0/DIDR2（按型号）"],
        "其他 AVR 分为经典 megaAVR（ATmega1284P/ATmega644 等，使用 ADMUX/ADCSRA/ADCL/ADCH）与 megaAVR 0 系列（ATmega4809 等，使用 ADC0.MUXPOS/COMMAND/RES 等新寄存器）；参考电压、通道数与封装强相关，必须查对应 Datasheet；AVCC/AREF 去耦 100nF；megaAVR 0 系列有事件系统与 CCL，PWM 用 TCA0/TCD0，寄存器命名与经典 AVR 不同。",
        "ATmega1284P：Timer0/Timer1/Timer2（Timer1/2 16 位）；ATmega4809（megaAVR 0）：TCA0/TCD0/TCE0 多通道 PWM，16 位 TCD0 适合高精度电机/电源",
        ["ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图）", "ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）", "ATmega4809：PA0–PA7（TCA0 输出，按 DS 表）", "ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表）", "ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表）", "VCC/GND（5V/3.3V 与共地）"],
        ["ATmega1284P：TCCR0A/TCCR0B/OCR0A", "ATmega1284P：TCCR1A/TCCR1B/OCR1A", "ATmega1284P：TCCR2A/TCCR2B/OCR2A", "ATmega4809：TCA0.SINGLE.CTRLA", "ATmega4809：TCA0.SINGLE.PER", "ATmega4809：TCA0.SINGLE.CMP0", "ATmega4809：TCD0.CTRLA/CCMP", "TCD0.CMPASET/CMPACLR（megaAVR 0）"],
        "其他 AVR 的 PWM 分两套：经典 megaAVR（ATmega1284P）用 TCCR/OCR 寄存器，megaAVR 0 系列（ATmega4809）用 TCA0/TCD0/TCE0（TCA0.SINGLE/SPLIT 模式、TCD0 16 位可做高精度 PWM）；PWM 频率 = F_CPU / (N × (1+PER/TOP))；引脚与 GPIO 端口映射按 Board 变体（如 megaAVR Core 的 mega4809 引脚图）；迁移时不要直接套用经典 AVR 的 TCCR 代码。",
        "经典 megaAVR（ATmega1284P）与 megaAVR 0 系列（ATmega4809）均为 5V（部分 3.3V 型号按 DS），VCC/AVCC/AREF 去耦 100nF，复位 10k 上拉；ATmega4809 用 UPDI 单线下载，ATmega1284P 用 ISP；低功耗：经典 AVR 用 MCUCR/PRR + sleep，megaAVR 0 用 SLEEPCTRL + 外设门控；BOD 与看门狗按需配置，未用引脚确定电平。",
        "其他 AVR 用定时器 PWM（ATmega1284P：Timer0/1/2；ATmega4809：TCA0/TCD0）+ 外置 H 桥/电机驱动器；ATmega4809 的 TCD0 16 位可做较高精度电机/舵机 PWM；电机 VM 与逻辑电源分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器用中断/PCINT；电流采样用 ADC（ATmega1284P PA0–PA7，ATmega4809 按 DS 表）；GPIO 驱动能力有限必须外置驱动。",
        "其他 AVR 电池供电：ATmega1284P/ATmega4809 典型 5V（部分宽压型号 1.8–5.5V 按 DS），单节锂电需 Boost 升压或选 3.3V 版本；电池分压（100k/100k + 100nF）接 ADC 通道；充电/保护板按电池规格选型；低功耗用 power-down + 关 ADC/定时器/看门狗/外设，ATmega4809 用 SLEEPCTRL 与门控；注意板载 USB 转串口/LDO 静态电流。")

avr_put("avr-toolchain",
        "AVR 工具链与模拟/电源/电机相关配置：ADC/PWM 寄存器编译检查、熔丝（BOD/时钟/复位）与 ISP/UPDI 下载",
        ["ISP 引脚：MOSI/MISO/SCK/RESET/VCC/GND（按板卡 6/10-pin 定义）", "UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉）", "串口 TX/RX/GND（日志与调试）", "VCC/AVCC/AREF（编程时供电与参考）", "BOOT/RESET 按键（下载/复位）", "板载 LED（心跳/状态，按板卡引脚）"],
        ["AVR_ISP 编程接口寄存器/SPI（按芯片）", "FUSE.LOW/HIGH/EXTENDED（时钟、BOD、WDTON、BOOTRST、RSTDISBL）", "MCUSR（复位原因）", "MCUCR/SMCR（睡眠）", "PRR0/PRR1（外设省电）", "WDTCSR（看门狗）"],
        "AVR 工具链：avr-gcc 14.2 + avr-libc 2.2.0 + avrdude 8.1 + Arduino CLI 1.2.x；SPI ISP 下载需 MOSI/MISO/SCK/RESET 与目标板共地并供电；熔丝修改前先读出备份，确认时钟源（外部晶振/内部 RC）、BOD 电平、BOOTRST、SPIEN、WDTON、RSTDISBL（会禁用复位，慎改）；CKDIV8 影响时钟与延时/PWM/ADC 时钟；UPDI 用于 tinyAVR 0/1/megaAVR 0。",
        "AVR 工具链 PWM：avr-gcc 编译后核对 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器配置 PWM，示波器/逻辑分析仪测频率与占空比",
        ["PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图）", "ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后使用）", "串口 TX/RX/GND（调试日志）", "VCC/AVCC/AREF（供电与参考）", "BOOT/RESET 按键", "板载 LED（状态指示）"],
        ["TCCR0A/TCCR0B/OCR0A", "TCCR1A/TCCR1B/OCR1A", "TCCR2A/TCCR2B/OCR2A", "ADMUX/ADCSRA/ADCL/ADCH", "MCUCR/SMCR/PRR0", "WDTCSR"],
        "AVR 工具链编译 PWM 固件时，avr-gcc 的 -DF_CPU 必须与板卡实际时钟/熔丝一致，否则延时、PWM 频率与串口波特率全部偏差；analogWrite()/TCCR 寄存器方式均可用，Arduino 的 Timer0 被 millis()/delay() 占用；烧录用 avrdude（USBasp/USBtinyISP/Arduino as ISP），熔丝改前先读备份；PWM 实测用示波器/逻辑分析仪，注意探头接地与电机噪声隔离。",
        "AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝配置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）核对；先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点确认转换完成与标志清除。",
        "AVR 工具链用于电机/电源调试：用 avr-gcc 编译 PWM 与 ADC 固件，avrdude 烧录并读回校验；示波器/逻辑分析仪测 PWM 频率/占空比与死区（软件死区），电流探头/采样电阻测电机电流；烧录线与电机线分开走线，避免电机噪声导致 ISP 校验失败；修改时钟熔丝后重算 PWM/ADC 参数；量产可用 pogo pin 测试点。",
        "AVR 工具链用于电池供电低功耗固件开发：用 avrdude 读/写熔丝配置 BOD 电平、关闭未用时钟与 debugWIRE；用电流表测 sleep 电流；编译时用 -Os 与关闭未用外设；电池电压采样代码与 ADC 参考/分压匹配；Bootloader 可用 BOOTRST + 串口/无线；烧录后断开 ISP 线避免漏电。",
        cmds_extra=["avr-gcc --version", "avrdude -c usbasp -p m328p -U lfuse:r:-:h", "avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i"])

# ===================================================================== 8051 家族
def mcs_put(key, adc_inst, adc_pins, adc_regs, adc_note, pwm_inst, pwm_pins, pwm_regs, pwm_note, pwr_note, motor_note, batt_note, adc_internal=True, pwm_hw=True):
    m = SUB[key]
    put(key,
        adc=B(adc_inst, adc_pins, adc_regs,
              ["ADC 初始化与通道选择（ADC_CONTR/ADMUX）", "启动 ADC 转换并等待完成标志", "读取结果寄存器并换算电压", "ADC 参考/电源与输入引脚配置", "ADC 中断或查询方式读取", "ADC 软件滤波/校准"],
              ["ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错）", "ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）", "ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）", "输入电压超过 VCC/参考导致损坏/饱和", "查询标志未清/中断未响应导致卡死", "分压电阻过大导致采样不准"],
              adc_note, _cmds(m)),
        pwm=B(pwm_inst, pwm_pins, pwm_regs,
              ["PWM 定时器/增强 PWM 初始化", "设置周期与占空比寄存器", "使能 PWM 输出与引脚切换", "启动/停止 PWM 与同步更新", "PWM 中断/刹车配置（支持型号）", "占空比限幅/死区处理（软件/硬件）"],
              ["PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）", "PWM 频率不对（时钟分频/周期寄存器计算错）", "占空比 0%/100% 边界反转或不变", "舵机抖动（50Hz 周期误差/供电不足）", "增强 PWM 寄存器写保护未解除（P_SW2 等）", "软件 PWM 被中断打断导致抖动/丢周期"],
              pwm_note, _cmds(m)),
        power=B(f"{m['label']} 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式",
                ["VCC（3.3V/5V 按型号）", "GND（数字/模拟地单点汇接）", "RST/RESET（高电平复位，10uF + 10k 典型电路，按手册）", "XTAL1/XTAL2 或内部 IRC（时钟源，按型号）", "VREF/AVCC（ADC 参考/模拟电源，按型号）", "电源去耦 100nF + 10uF（就近 VCC-GND）"],
                ["PCON（IDL/PD 位）", "AUXR/AUXR2（时钟分频/外设门控）", "IE/IE2/IP（中断使能/优先级）", "WDT_CONTR（看门狗）", "P_SW2（扩展 SFR 访问）", "电源监控/掉电检测寄存器（按型号）"],
                ["sleep/idle 模式（PCON IDL/PD）", "定时器中断唤醒", "外部中断唤醒（INT0/INT1）", "看门狗喂狗/复位", "ADC/外设时钟门控（按型号）", "串口下载/冷启动（STC-ISP）"],
                ["MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）", "5V 系统与 3.3V 模块电平不匹配", "VCC 去耦不足导致 ADC/PWM 不稳定", "IDL/PD 模式电流偏高（外设未关/引脚悬空）", "看门狗未喂狗或无法关闭（熔丝/选项配置）", "扩展 SFR 未开（P_SW2）导致写寄存器无效"],
                pwr_note, _cmds(m)),
        motor=B(f"{m['label']} 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）",
                ["PWM 输出引脚（P1/P2/P3 等，按型号引脚图）", "方向/使能 GPIO（H 桥 IN1/IN2/EN）", "编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）", "ADC 通道（电流采样，支持型号）", "VCC/5V/GND（逻辑与电机电源共地）", "上拉/限流电阻（8051 端口为准双向，输出高需上拉）"],
                ["TMOD", "TCON", "TH0/TL0", "TH1/TL1", "PWMCFG/PWMCKS/PWMC（STC 增强 PWM）", "P1/P2/P3（端口数据寄存器）", "ADC_CONTR（支持型号）"],
                ["定时器 0/1 初始化与中断", "GPIO 方向/端口写 1 准双向配置", "软件 PWM/增强 PWM 设置占空比", "外部中断配置（IT0/IT1/EX0/EX1）", "ADC 读取（支持型号）", "看门狗喂狗"],
                ["电机不转（H 桥使能/方向错或 PWM 占空比为 0）", "8051 端口高电平驱动能力弱（需上拉/三极管驱动）", "MCU 复位（电机启动电流拉低 5V）", "PWM 频率/占空比异常（定时器初值/模式计算错）", "增强 PWM 寄存器写保护未解除（P_SW2 等）", "电机噪声导致 ADC/串口异常（去耦/隔离不足）"],
                motor_note, _cmds(m)),
        battery=B(f"{m['label']} 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗",
                  ["ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）", "VCC/5V（系统电源，电池经充电/保护板与稳压提供）", "GND（数字/模拟地单点汇接）", "RST/RESET（复位）", "VREF/AVCC（ADC 参考/模拟电源，按型号）", "电池 B+/B-、保护板 P+/P- 与充电板接线点"],
                  ["ADC_CONTR（支持型号）", "ADC_RES/ADC_RESL（支持型号）", "PCON（IDL/PD）", "IE/IE2（中断）", "WDT_CONTR（看门狗）", "P1/P3（外置 ADC/状态读取）"],
                  ["ADC 采样与换算", "软件/硬件滤波", "idle/掉电模式与唤醒", "低电检测/比较器查询", "看门狗喂狗", "充电状态 GPIO 读取"],
                  ["电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）", "充电板发热/不充电（5V 输入不足/过放/保护板触发）", "MCU 复位（电池内阻大或稳压跌落）", "过放损坏（无保护板或欠压阈值未实现）", "低功耗电流偏高（外设未关/引脚悬空）", "5V 系统与 3.3V 模块电平不匹配"],
                  batt_note, _cmds(m)),
        adc_internal=adc_internal, dac=False, hrtim=False, pwm_hw=pwm_hw)


mcs_put("classic51",
        "经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测",
        ["P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线）", "P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块）", "P3.4/P3.5（定时器外部输入/比较器输出）", "P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115）", "P2.0–P2.7（并行显示/ADC0809 地址/数据复用）", "VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚）"],
        ["外部 ADC 接口寄存器（软件模拟/并口）", "TMOD（定时器模式）", "TCON（定时器控制）", "SCON/SBUF（串口读取外置 ADC）", "P1/P3（GPIO 数据寄存器）", "IE/IP（中断使能/优先级）"],
        "经典 8051（AT89S51/AT89C51）没有内置 ADC/DAC，只能外接 SPI/I2C 并行 ADC（如 MCP3008/ADS1115/ADC0809）或用比较器做阈值检测；P1/P2/P3 为准双向口，输出高电平驱动能力弱需上拉/三极管；外置 ADC 需软件模拟时序（NOP 延时）或并口控制；5V 系统，外置 ADC 电平需匹配；模拟地与数字地单点汇接。",
        "经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM",
        ["P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）", "P1.2–P1.5（多路 LED/舵机控制，经驱动）", "P3.4/P3.5（Timer0/Timer1 外部计数输入）", "P2.0–P2.7（并行输出/显示/驱动扩展）", "P3.0/P3.1（串口调试/舵机控制指令）", "VCC/GND（5V 与共地）"],
        ["TMOD", "TCON", "TH0", "TL0", "TH1", "TL1", "P1", "P3", "IE"],
        "经典 8051 只有 Timer0/Timer1（16 位定时/计数，TMOD/TCON/THx/TLx），无硬件 PWM：软件 PWM 在定时器中断里翻转 P1.x 并计数，频率越高占空比分辨率越低（12T 内核 12MHz 时中断开销大）；多路舵机建议外置 PCA9685（I2C）或专用驱动；P1–P3 准双向口输出高需上拉，直接驱动 LED 用灌电流（低有效）更稳；5V 逻辑。",
        "经典 8051（AT89S51/AT89C51）5V 供电（4.0–5.5V 按型号），最小系统：VCC/GND、EA 接高（用内部 Flash）、RST 高电平复位（10uF + 10k）、XTAL 11.0592MHz/12MHz + 22pF 负载电容；未用 P0 口需外接上拉；低功耗可用 IDL/PD（PCON），看门狗通常需外置（或选用带 WDT 型号）；5V TTL 电平与 3.3V 模块需电平转换；编程可用 ISP（AT89S51/52 支持 SPI ISP）或并行编程器。",
        "经典 8051 用软件 PWM（Timer0/Timer1 中断）或外置 PCA9685 + 三极管/MOSFET/H 桥（L298N/TB6612）驱动电机/舵机；P1–P3 准双向口驱动能力弱（灌电流约十几 mA、拉电流更弱），必须用三极管/MOSFET/驱动芯片并加基极/栅极电阻；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管；编码器/限位用 INT0/INT1 或查询；电流采样需外置 ADC。",
        "经典 8051 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V（或 2×AA/3×AA 电池组）；电池电压分压（100k/100k + 100nF）接外置 ADC（MCP3008/ADS1115）或比较器做低电检测（无内置 ADC）；充电板（TP4056）与保护板按电池规格选型；低功耗用 IDL/PD 模式 + 关闭未用外设，注意 8051 板卡 LDO/指示灯/下载电路静态电流；RST 电路在电池缓慢上升时需可靠复位。",
        adc_internal=False, pwm_hw=False)

mcs_put("stc89",
        "STC89 系列（STC89C51RC/RD+ 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值/低电检测",
        ["P1.0–P1.7（外接 ADC 控制/数据或 ADC0809 总线）", "P1.3/P1.4（软件 I2C 接 ADS1115 示例，按板级）", "P3.0/P3.1（UART ISP 下载/调试）", "P3.2/P3.3（INT0/INT1 外部中断/比较器输出）", "P2.0–P2.7（并行显示/外扩 ADC 地址数据）", "VCC/GND/RST/XTAL（5V 最小系统）"],
        ["外部 ADC 接口寄存器（软件模拟/并口）", "TMOD", "TCON", "SCON/SBUF", "P1/P2/P3", "IE/IP"],
        "STC89 是增强型 8051（默认 12T，可配置 6T 双倍速），同样无内置 ADC，需外接 ADC 或比较器；P1/P2/P3 准双向口输出高需上拉；支持 UART ISP 冷启动下载（STC-ISP/stcgal），下载时先断电再上电；5V 供电（STC89C51RC/RD+ 4.0–5.5V，按手册），晶振常用 11.0592MHz/12MHz；注意外置 ADC 与 8051 电平/时序匹配。",
        "STC89 部分型号带 PCA/PWM（3 个 PCA 模块可输出 PWM），也可用 Timer0/Timer1 软件 PWM；多路舵机建议外置 PCA9685",
        ["P1.0/P1.1（PCA/PWM 或软件 PWM 输出，按型号 PCA 引脚）", "P1.2–P1.5（多路控制/状态灯）", "P3.4/P3.5（Timer0/Timer1 外部输入）", "P2.0–P2.7（并行驱动/显示）", "P3.0/P3.1（串口调试/下载）", "VCC/GND（5V 与共地）"],
        ["CCON", "CMOD", "CL", "CH", "CCAPM0/CCAPM1", "CCAP0/CCAP1", "TMOD", "TCON", "TH0/TL0", "IE"],
        "STC89 的 PCA 模块（CCON/CMOD/CL/CH/CCAPMx/CCAPx）在部分型号提供 3 路 PWM（8 位），其余用 Timer0/Timer1 软件 PWM；STC89 默认 12T，可配置 6T 双倍速（按 STC89 手册选项），改变后定时/串口/PWM 全部需重算；与经典 8051 一样端口输出高需上拉，驱动电机/舵机要外置驱动；PWM 频率/占空比按 PCA 时钟与初值计算。",
        "STC89 典型 5V 供电（4.0–5.5V 按手册），最小系统：VCC/GND、RST（高电平复位，10uF+10k）、XTAL（11.0592MHz/12MHz + 22pF）、EA 接高；支持 UART ISP 冷启动下载（P3.0/P3.1），下载时断电再上电；低功耗可用 IDL/PD（PCON）+ 关闭外设，看门狗按型号选配；5V 与 3.3V 模块需电平转换；去耦 100nF 就近 VCC-GND。",
        "STC89 用 PCA/PWM 或 Timer 软件 PWM + 外置 H 桥（L298N/TB6612/L9110）驱动电机/舵机；端口准双向驱动弱，输出高需上拉、驱动大电流负载用三极管/MOSFET；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器/限位用 INT0/INT1（P3.2/P3.3）或查询；无内置 ADC，电流采样需外置 ADC。",
        "STC89 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V（或 3×AA 电池组）；电池电压分压（100k/100k + 100nF）接外置 ADC（MCP3008/ADS1115）或比较器做低电检测；充电板（TP4056）与保护板按电池规格选型；低功耗用 IDL/PD + 关外设，注意板载 LDO/指示灯/下载电路静态电流；STC89 冷启动下载会断电重启，电池供电时注意别影响系统。",
        adc_internal=False, pwm_hw=False)

mcs_put("stc15",
        "STC15 系列（STC15F2K60S2/STC15W4K 等）：8 路 10 位 ADC（按型号），通道可选 P1.0–P1.7 等，参考为 VCC/内部基准（按型号）",
        ["P1.0–P1.7（ADC 通道，STC15W4K/STC15F2K60S2 按手册）", "P5.4/P5.5（部分型号 ADC/普通 IO，按 DS）", "ADC 参考/VCC（ADC 电源与参考，去耦 100nF+10uF）", "GND（模拟地就近回流）", "P3.0/P3.1（UART 调试/下载）", "P1.0（电池分压/光敏采样常用）"],
        ["P1ASF", "ADC_CONTR", "ADC_RES", "ADC_RESL", "CLK_DIV", "PCON"],
        "STC15 是 1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍），ADC 为 10 位（8 路，按型号），通过 P1ASF 选择模拟引脚、ADC_CONTR 选择通道/启动/设置速度，ADC_RES/ADC_RESL 保存结果（高/低位对齐按手册）；参考为 VCC（需稳定去耦，VCC 波动直接影响 ADC 精度）；模拟引脚需配置为模拟输入并关闭数字功能；1T 内核下定时/ADC 时钟/串口波特率全部与经典 8051 不同，按 STC15 手册重算。",
        "STC15 增强 PWM（PWMCFG/PWMCKS/PWMC/PWMxT1/PWMxT2，多通道 15 位）与 PCA/PWM（按型号）；1T 内核",
        ["P1.0/P1.1（增强 PWM 或 PCA 输出，按型号引脚切换）", "P1.2–P1.7（多路 PWM/ADC 复用）", "P3.2/P3.3（INT0/INT1 或 PWM 备用，按手册）", "P2.0–P2.7（并行驱动/显示）", "P5.4/P5.5（部分型号 PWM/IO，按 DS）", "VCC/GND（3.3V/5V 按型号与共地）"],
        ["PWMCFG", "PWMCKS", "PWMC", "PWM2T1", "PWM2T2", "PWM3T1", "PWM3T2", "CCON", "CMOD", "CCAPM0"],
        "STC15 带增强 PWM（PWMCFG/PWMCKS/PWMC/PWMxT1/PWMxT2，多通道 15 位，支持互补/死区/刹车按型号）与 PCA/PWM（按型号）；1T 内核时钟更快，PWM 频率/占空比按 STC15 手册公式与时钟分频计算；引脚切换/外设复用需按型号手册配置（部分经 P_SW2/P_SW1 等）；舵机 50Hz 需按 15 位计数范围选时钟分频；驱动能力有限，外接驱动。",
        "STC15 典型 2.5–5.5V（按型号，常用 5V/3.3V），1T 内核，内部高精度 IRC 可省晶振（也可外接晶振，按型号）；去耦 100nF + 10uF 就近 VCC-GND；RST 高电平复位（内部复位 + 外部 RC 按手册）；低功耗可用 IDL/PD + 关闭外设时钟/ADC；支持 UART ISP 冷启动下载（STC-ISP/stcgal）；5V 与 3.3V 模块电平需转换。",
        "STC15 用增强 PWM（多通道 15 位，带互补/死区按型号）或 PCA/PWM + 外置 H 桥/舵机驱动；增强 PWM 适合半桥/电机控制（按型号支持互补/死区），驱动能力有限必须外置栅极驱动器/MOSFET 或 H 桥模块；电机 VM 与 MCU 电源分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器/限位用 INT0/INT1 或 PCA 捕获；电流采样用 ADC 通道（P1.x）。",
        "STC15 电池供电：典型 2.5–5.5V（按型号），单节锂电 3.7V 可直接供 STC15W4K（按 DS 电压范围），5V 型号需 Boost 或 LDO；电池分压（100k/100k + 100nF）接 ADC 通道（参考 VCC，需稳定 LDO 或按比例测量）；充电板/保护板按电池规格选型；低功耗用 IDL/PD + 关 ADC/外设，注意内部 IRC 与掉电唤醒配置（按手册）。",
        adc_internal=True, pwm_hw=True)

mcs_put("stc8",
        "STC8 系列（STC8H8K64U/STC8A8K64D4 等）：最高 15 路 12 位 ADC（按型号），参考可选 VCC/内部基准（按型号），支持模拟比较器",
        ["P1.0–P1.7（ADC 通道，STC8H 常用）", "P0.0–P0.6（ADC 通道，按型号/封装）", "P5.4/P5.5（ADC/普通 IO，按 DS）", "AVCC/VREF（模拟电源与参考，去耦 100nF+10uF）", "GND（模拟地就近回流）", "P3.0/P3.1（UART1 下载/调试）"],
        ["P_SW2", "ADC_CONTR", "ADC_RES", "ADC_RESL", "ADCCFG", "P1M0/P1M1（端口模式）"],
        "STC8H/STC8A 的 ADC 最高 12 位、最多 15 路（按型号/封装），通过 ADC_CONTR 选择通道/启动/速度，ADC_RES/ADC_RESL 保存结果，ADCCFG 配置对齐/速度；访问扩展 SFR（ADC 等）需先置 P_SW2|=0x80；参考可选 VCC 或内部基准（按型号/手册），VCC 波动将影响精度；模拟引脚配置为高阻输入/模拟模式并关闭数字功能；1T 内核下时钟与采样时间按 STC8 手册计算。",
        "STC8H 带 8 路 15 位增强 PWM（互补/死区/刹车/触发 ADC，按型号）与 6 路 PCA/PWM；支持硬件 I2C/SPI（按型号）",
        ["P1.0/P1.1（增强 PWM/PCA 输出，按型号切换）", "P2.0–P2.7（增强 PWM/并行显示复用，按手册）", "P0.0–P0.7（GPIO/显示/外设扩展，按封装）", "P3.2/P3.3（INT0/INT1/外设，按手册）", "P5.4/P5.5（部分型号 PWM/IO，按 DS）", "P1.0–P1.7（ADC/PWM 复用，需按引脚规划）"],
        ["PWMCFG", "PWMCKS", "PWMC", "PWMxT1/PWMxT2（8 通道，按手册）", "CCON", "CMOD", "CCAPM0", "P_SW2"],
        "STC8H 增强 PWM 为 15 位、8 通道（按型号），支持互补/死区/刹车/外部触发 ADC，寄存器 PWMCFG/PWMCKS/PWMC/PWMxT1/PWMxT2；同时有 PCA/PWM（CCON/CMOD/CCAPMx/CCAPx）；访问扩展 SFR 需 P_SW2|=0x80；1T 内核算 PWM 频率 = 时钟 / (分频 × 周期)；引脚切换/外设映射按 STC8H 手册（如 P_SW2/P_SW1）；增强 PWM 适合电机/电源半桥，驱动需外置栅极驱动器。",
        "STC8 典型 1.9–5.5V（按型号/手册），1T 内核，内部高精度 IRC 可选，支持 USB/UART 下载（STC-ISP/stcgal，STC8H8K64U 带 USB）；去耦 100nF + 10uF 就近 VCC/AVCC-GND；低功耗可用 IDL/PD + 关闭外设/ADC + 端口模式配置；模拟电源 AVCC 稳定对 ADC 精度关键；RST 与下载电路按 STC-ISP 说明设计（冷启动/USB 下载）。",
        "STC8H 用 15 位增强 PWM（8 通道，互补/死区/刹车/触发 ADC）+ 外置栅极驱动器/半桥或 H 桥驱动电机；增强 PWM 可做 FOC/数字电源入门（按型号），但需外置功率级与电流采样运放；电机 VM 与 MCU 电源分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器用 PCA/外部中断；电流采样用 ADC 与 PWM 触发同步（按型号支持）。",
        "STC8 电池供电：典型 1.9–5.5V（按型号），单节锂电 3.7V 可直接供 STC8H（按 DS 范围）或经 LDO 3.3V；电池分压（100k/100k + 100nF）接 ADC 通道（参考 VCC/内部基准按型号，需按比例或稳压测量）；充电板/保护板按电池规格选型；低功耗用 IDL/PD + 关 ADC/外设/端口高阻，注意 USB/UART 下载电路漏电；STC8H 带 USB 下载时 VBUS 检测电路按参考设计。",
        adc_internal=True, pwm_hw=True)

mcs_put("mcs51-toolchain",
        "8051 工具链与模拟/电源/电机相关配置：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试",
        ["STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载）", "STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+）", "VCC/GND（5V/3.3V 按型号）", "RST/RESET（复位/冷启动）", "XTAL/IRC（时钟源配置）", "调试串口/逻辑分析仪测试点"],
        ["SFR/扩展 SFR（P_SW2 使能）", "STC-ISP 选项字节（时钟分频/复位脚/看门狗）", "TMOD/TCON（定时器）", "PCON（IDL/PD）", "ADC_CONTR/ADC_RES（ADC 支持型号）", "PWMCFG/PWMC（STC 增强 PWM）"],
        "8051 工具链：SDCC 4.4.0（开源 C 编译器，语法与 Keil 有差异：__sbit/__at/中断号等）或 Keil C51 9.61；下载用 STC-ISP v6.9x（GUI）或 stcgal 1.6（命令行，需冷启动：先点下载再给 MCU 上电）；STC8 扩展 SFR 访问需 P_SW2|=0x80；选项字节/熔丝在 STC-ISP 中配置（时钟分频、复位脚功能、看门狗、下载波特率）；仿真可用 uCsim；下载线与电机/大电流线分开。",
        "8051 工具链 PWM 编译与验证：SDCC/Keil 编译定时器或增强 PWM 固件，STC-ISP/stcgal 下载后用示波器/逻辑分析仪测频率/占空比；STC8 增强 PWM 访问需 P_SW2|=0x80",
        ["PWM 输出引脚（P1/P2/P3 等，按型号引脚图）", "UART 下载引脚 P3.0/P3.1（与 PWM 引脚可能复用，需下载后使用）", "VCC/GND（5V/3.3V 按型号）", "RST/RESET（复位/冷启动）", "XTAL/IRC（时钟源）", "调试串口/逻辑分析仪测试点"],
        ["TMOD", "TCON", "TH0/TL0", "PWMCFG", "PWMCKS", "PWMC", "PWMxT1/PWMxT2", "P_SW2"],
        "8051 工具链用于编译/烧录/调试模拟与电机控制固件：PWM 频率/占空比通过示波器/逻辑分析仪实测核对；ADC 用已知电压源/万用表对比校准；下载与调试时电机断电或以限流电源供电；STC-ISP 选项配置（时钟分频/复位脚/看门狗）改动后重算定时器与 PWM；量产烧录用离线脱机编程器或测试治具。",
        "8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项配置时钟/复位脚/看门狗；ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR；用万用表/已知电压源校准分压比与 ADC 结果，串口日志或逻辑分析仪观察采样时序。",
        "8051 工具链用于电池供电低功耗固件开发：编译时 -Os 优化，关闭未用外设与中断；用 STC-ISP 配置时钟分频/掉电唤醒/看门狗；用电流表/示波器测 IDL/PD 电流；电池电压采样代码按是否内置 ADC 选择内置 ADC 或外置 ADC（MCP3008/ADS1115）；下载电路（USB-TTL）在电池供电时可断开避免漏电。",
        "8051 工具链电池/充电管理调试：编译低功耗采样固件，STC-ISP 配置掉电唤醒与看门狗；电池分压接内置 ADC（STC8/STC15/STC89 支持型号）或外置 ADC（经典 51），用万用表校准；电流表测 IDL/PD 电流；充电板/保护板按电池规格选型，下载线断开避免漏电。",
        adc_internal=True, pwm_hw=True)

# ===================================================================== MSP430
def msp_put(key, adc_inst, adc_pins, adc_regs, adc_note, pwm_inst, pwm_pins, pwm_regs, pwm_note, pwr_note, motor_note, batt_note):
    m = SUB[key]
    put(key,
        adc=B(adc_inst, adc_pins, adc_regs,
              ["ADC10/ADC12/SDADC 初始化与参考选择", "通道选择与采样保持时间配置", "启动转换/读取结果（查询或中断）", "多通道序列采样与 DMA/传输", "内部温度/参考通道读取", "ADC 校准与软件滤波"],
              ["ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）", "ADC 参考电压/通道配置错误导致读数偏差", "ADC10/ADC12 转换标志未清或 ENC 未置导致不转换", "采样保持时间不足导致高阻源读数偏低", "输入电压超过 AVCC/REF 损坏/饱和", "低功耗下 ADC 时钟源未就绪或未重新配置"],
              adc_note, _cmds(m)),
        pwm=B(pwm_inst, pwm_pins, pwm_regs,
              ["Timer_A/B 计数模式与时钟源配置", "CCR0 周期与 CCRx 占空比设置", "OUTMOD 输出模式与引脚复用", "定时器中断与捕获配置", "多通道同步 PWM/死区（按型号）", "停止/启动定时器与更新 CCR"],
              ["PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）", "PWM 频率不对（时钟源/分频/CCR0 计算错）", "舵机抖动（50Hz 周期误差/供电不足）", "占空比 0%/100% 边界配置错误", "Timer_A 与 Timer_B 通道/引脚映射混淆", "低功耗下定时器时钟停止导致 PWM 消失"],
              pwm_note, _cmds(m)),
        power=B(f"{m['label']} 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒",
                ["VCC/DVCC（1.8–3.6V，按型号）", "GND/DVSS（数字地/模拟地单点汇接）", "AVCC（模拟电源，去耦 100nF+10uF）", "VCORE（内核电压，需按 DS 接电容，不可外接负载）", "RST/NMI（复位，47k 上拉 + 1nF 对地典型）", "TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）"],
                ["SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）", "UCSCTL0–UCSCTL12（按型号）", "PMMCTL0/PMMCTL1", "WDTCTL", "P1IE/P1IES/P1IFG", "PxSEL0/PxSEL1"],
                ["__bis_SR_register(LPM3_bits | GIE)", "__low_power_mode_off_on_exit()", "__delay_cycles()", "WDTCTL = WDTPW | WDTHOLD", "PMMCTL0 = PMMPW（解锁）", "UCSCTL 配置", "GPIO 中断唤醒配置"],
                ["LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）", "MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）", "VCORE 电容缺失/错误导致不稳定", "低功耗唤醒失败（中断未使能或 LPM 位配置错）", "AVCC/REF 去耦不足导致 ADC 误差", "3.3V 与 5V 模块电平不匹配"],
                pwr_note, _cmds(m)),
        motor=B(f"{m['label']} 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N",
                ["Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）", "方向/使能 GPIO（H 桥 IN1/IN2/EN）", "编码器 A/B 输入（P1/P2 中断引脚）", "限位/急停输入（上拉 + 去抖）", "ADC 电流采样引脚（A0–A7 等，按型号）", "VCC/3.3V/GND（逻辑与电机电源共地）"],
                ["TA0CTL", "TA0CCTL0", "TA0CCR0", "TA0CCTL1", "TA0CCR1", "TA1CTL", "TB0CTL", "P1DIR/P1SEL"],
                ["Timer_A 初始化（TA0CTL/TASSEL）", "设置 TA0CCR0 周期与 TA0CCRx 占空比", "配置 P1SEL/P2SEL 输出", "P1/P2 中断配置（编码器/限位）", "ADC12/ADC10 采样", "低功耗模式与唤醒"],
                ["电机不转（H 桥使能/方向错或 PWM 占空比为 0）", "H 桥发烫（无死区/续流或电流超限）", "MCU 复位（电机启动电流拉低 3.3V）", "编码器丢步（无上拉/抖动/中断未清）", "Timer_A/B 输出引脚或 OUTMOD 配置错", "GPIO 驱动电流不足直接驱动电机/继电器"],
                motor_note, _cmds(m)),
        battery=B(f"{m['label']} 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板",
                  ["ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号）", "VCC/DVCC（1.8–3.6V 系统电源）", "AVCC（模拟电源，去耦 100nF+10uF）", "GND（数字/模拟地单点汇接）", "RST/NMI 与 SBW 调试引脚", "电池 B+/B-、保护板 P+/P- 与充电板接线点"],
                  [adc_regs[0], adc_regs[1], adc_regs[-1], "SR", "PMMCTL0", "WDTCTL"],
                  ["ADC 采样与换算", "LPM3/LPM4 进入与定时唤醒", "RTC/定时器唤醒配置", "看门狗喂狗", "GPIO 中断唤醒（充电状态）", "低电检测/比较器"],
                  ["电池电压读数偏差（分压电阻/参考/采样时间）", "充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）", "MCU 复位（电池内阻大或 LDO 跌落）", "过放损坏（无保护板或欠压阈值未实现）", "LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）", "1.8–3.6V 供电与 5V 模块电平不匹配"],
                  batt_note, _cmds(m)),
        adc_internal=True, dac=False, hrtim=False)


def _msp_g2():
    msp_put("msp430g2",
            "ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）",
            ["P1.0/A0（ADC10 通道 0，电池/光敏采样常用）", "P1.1/A1（ADC10 通道 1）", "P1.2/A2（ADC10 通道 2）", "P1.3/A3（ADC10 通道 3）", "P1.4/A4（ADC10 通道 4）", "P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用）"],
            ["ADC10CTL0", "ADC10CTL1", "ADC10AE0", "ADC10MEM", "ADC10DTC0", "ADC10DTC1", "ADC10SA"],
            "MSP430G2 LaunchPad（MSP430G2553）的 ADC10 为 10 位、8 通道（A0–A7，P1.0–P1.7），参考可选 VCC、内部 1.5V 或外部（VeREF+/VREF+ 引脚）；模拟引脚设 P1SEL/P1SEL2 为模拟功能并关闭上下拉；AVCC/DVCC 加 100nF+10uF；高阻源增大采样保持时间（ADC10SHTx）或加 100nF；可用 DTC 自动多次采样；注意 LaunchPad 板载 LED/按键与 A0–A7 复用。",
            "Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；也可用 Timer_A 捕获/比较",
            ["P1.2（TA0.1，PWM 输出示例）", "P1.6（TA0.1 或 TA1 复用，按型号/板级）", "P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED）", "P1.0/P1.7（定时器/ADC 复用，按 AF 表）", "P2.0–P2.7（LaunchPad 扩展排针，按板级）", "VCC/GND（3.3V 与共地）"],
            ["TA0CTL", "TA0CCTL0", "TA0CCR0", "TA0CCTL1", "TA0CCR1", "TA0CCTL2", "TA0CCR2", "TA0EX0"],
            "MSP430G2（G2553）的 Timer_A2 有 TA0CCR0/CCR1/CCR2 三个 CCR，可输出多路 PWM（OUTMOD 模式），无高级互补/死区；PWM 频率 = SMCLK / (分频 × (CCR0+1))，占空比由 CCRx/CCR0 决定；引脚需配置 P1SEL/P1SEL2 选择外设功能；舵机 50Hz 用 SMCLK 1MHz、CCR0=20000、CCRx=500–2500；LaunchPad 板载 LED/按键与部分引脚复用需查板级原理图。",
            "MSP430G2 LaunchPad 典型 3.3V（1.8–3.6V 按 DS），板载 LDO 从 USB 5V 供电，带隔离跳线/电流测量点；去耦 100nF+10uF；低功耗 LPM0–LPM4（LPM4 约亚微安级按 DS），可用 P1/P2 中断、Timer_A、RTC（按型号）唤醒；调试用 SBW（TEST/SBWTCK/SBWTDIO 两线），测低功耗时需断开调试器或使用 EnergyTrace；未用引脚设输出低或输入上拉避免漏电。",
            "MSP430G2 用 Timer_A2 PWM（TA0.1/TA0.2）+ 外置 H 桥（DRV8833/TB6612）或三极管驱动小舵机；LaunchPad 3.3V 输出电流有限，电机/舵机必须独立供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管；编码器接 P1/P2 中断引脚；电流采样用 ADC10 A0–A7；GPIO 驱动能力弱，必须外置三极管/MOSFET/H 桥，勿直接驱动电机。",
            "MSP430G2 LaunchPad 由 USB 5V 或外部 3.3V 供电（1.8–3.6V 按 DS）：单节锂电 3.7V 需先降压到 3.3V 或选用低压 LDO；电池分压（100k/100k + 100nF）接 A0/A1，参考用 VCC 或内部 1.5V（分压需匹配量程）；充电板（TP4056）与保护板按电池规格选型；低功耗 LPM3/LPM4 + 定时唤醒，测电流时断开 LaunchPad 隔离跳线并拔掉调试器；注意板载 LED/按键漏电。")
    SUPPORT["msp430g2"]["dac"] = False


_msp_g2()


def _msp_5xx(key):
    label = SUB[key]["label"]
    msp_put(key,
            f"{label}：ADC12_A（12 位 SAR，多通道，按型号/封装；支持序列采样与 DMA/传输）",
            ["P6.0/A0（ADC12 通道 A0，电池/光敏采样常用）", "P6.1/A1（ADC12 通道 A1）", "P6.2/A2（ADC12 通道 A2）", "P6.3/A3（ADC12 通道 A3）", "P6.4/A4（ADC12 通道 A4）", "P6.5/A5（ADC12 通道 A5，按型号/封装）"],
            ["ADC12CTL0", "ADC12CTL1", "ADC12CTL2", "ADC12CTL3", "ADC12MCTL0", "ADC12MEM0", "ADC12IER0", "ADC12IFG"],
            f"{label} 的 ADC12_A 为 12 位 SAR，通道映射/参考（AVCC、内部 1.5V/2.5V、外部 VeREF+/VREF+）按对应 DS 与 Family User's Guide SLAU208；模拟引脚设 PxSEL 并关闭上下拉；AVCC/DVCC 去耦 100nF+10uF；采样保持时间按源阻抗设置，高阻源加 100nF 或运放缓冲；使用序列模式/DMA 时注意转换存储寄存器与标志清除；无内置 DAC（按型号）。",
            "Timer_A0/Timer_A1（3–5 CCR，16 位）与 Timer_B0（7 CCR，16 位，支持分组/死区按型号）",
            ["P1.2/TA0.1（PWM 输出）", "P1.6/TA0.1 或 TA1（按型号/板级复用）", "P2.1/TA1.1（PWM 输出，按 AF 表）", "P2.4/TA1.2 或 TB0（按型号）", "P3.0–P3.7（TB0/TA 通道，按封装）", "VCC/GND（3.3V 与共地）"],
            ["TA0CTL", "TA0CCTL0", "TA0CCR0", "TA0CCR1", "TA1CTL", "TA1CCR0", "TB0CTL", "TB0CCR0", "TB0CCTL1"],
            f"{label} 的 Timer_A0/Timer_A1（16 位，各 3/5 个 CCR）与 Timer_B0（16 位，7 个 CCR，支持分组/死区按型号）可输出多路 PWM；频率 = SMCLK/ACLK / (分频 × (CCR0+1))，占空比由 CCRx/CCR0 决定；OUTMOD 与 PxSEL/PxSEL2 引脚复用按 SLAU208 与 DS 表；Timer_B 的 TBCLGRP/死区特性（按型号）可用于半桥；舵机 50Hz 与电机 PWM 需按 SMCLK 重算 CCR0/CCRx。",
            f"{label} 典型 3.3V（1.8–3.6V 按 DS），板卡 USB 5V 经 LDO/调试器供电；VCORE 引脚需接 DS 指定电容（不可外接负载）；AVCC/DVCC 去耦 100nF+10uF；低功耗 LPM0–LPM4/LPM4.5（按型号），可用 RTC/Timer_B/GPIO 中断唤醒；测低功耗需断开调试器（或 EnergyTrace 模式）；未用引脚设输出低/输入上拉；{label} 带 USB 型号注意 VBUS 供电与 LDO 配置。",
            f"{label} 用 Timer_A/Timer_B PWM + 外置 H 桥（DRV8833/TB6612/L298N）或舵机驱动；Timer_B 通道多，可做多路电机/舵机 PWM；GPIO 驱动能力有限必须外置栅极驱动/三极管；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器接 P1/P2 中断或 Timer 捕获；电流采样用 ADC12 A0–Ax，注意采样时刻与 PWM 同步。",
            f"{label} 电池供电：典型 1.8–3.6V，单节锂电 3.7V 经 LDO 降压或 2×AA/纽扣电池直接供电（按型号）；电池分压（100k/100k + 100nF）接 ADC12 通道，参考 AVCC 或内部 2.5V/1.5V（按分压比选量程）；USB 5V 与电池切换需防倒灌/电源路径；低功耗 LPM3/LPM4 + RTC/定时器唤醒；充电板（TP4056/电池管理）与保护板按电池规格选型，测功耗时断开调试器。")
    SUPPORT[key]["dac"] = False


_msp_5xx("msp430f5529")
_msp_5xx("msp430f5525")


def _msp_f6():
    msp_put("msp430f6xx",
            "MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A",
            ["SD24 差分输入（A0.0+/A0.0- 等，按型号/封装）", "SD24 参考/外部基准引脚（按 DS）", "ADC12 通道（P6.0/A0 等，按型号）", "AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF）", "GND（模拟地就近回流）", "LCD 段码引脚（按型号，复用需规划）"],
            ["SD24BCTL", "SD24BINCTL0", "SD24BCH0", "SD24BMEMH0/SD24BMEML0", "ADC12CTL0", "ADC12CTL1", "ADC12MEM0", "ADC12MCTL0"],
            "MSP430F6xx 带 24 位 ΣΔ ADC（SD24_B，差分输入，适合电桥/热电偶/电流采样/电池库仑计）与 12 位 ADC12_A；SD24 寄存器为 SD24BCTL/SD24BINCTLx/SD24BCHx/SD24BMEMHx/Lx（按 SLAU208 与型号手册）；ΣΔ 采样率与数字滤波器（OSR）影响噪声/速度；参考电压/输入范围按 DS；LCD 控制器与模拟引脚复用需按封装规划；混合信号布局注意模拟地/数字地单点汇接与去耦。",
            "Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）",
            ["P1.2/TA0.1（PWM 输出）", "P1.6/TA0.1/TA1（按型号/板级）", "P2.1/TA1.1（PWM 输出，按 AF 表）", "P3.0–P3.7（TB0/TA 通道，按封装）", "P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）", "VCC/GND（3.3V 与共地）"],
            ["TA0CTL", "TA0CCTL0", "TA0CCR0", "TA0CCR1", "TA1CTL", "TA1CCR0", "TB0CTL", "TB0CCR0", "TB0CCTL1"],
            "MSP430F6xx 的 Timer_A0/Timer_A1/Timer_B0（按型号）可输出多路 PWM，Timer_B0 通道数多并支持分组/死区（按型号）；频率 = SMCLK/ACLK / (分频 × (CCR0+1))；PxSEL/PxSEL2 引脚复用与 OUTMOD 按 SLAU208/DS 表；LCD 段码引脚与 PWM/ADC 引脚复用需按封装规划；舵机/电机 PWM 按 SMCLK 重算 CCR0/CCRx；低功耗下定时器时钟源可选 ACLK。",
            "MSP430F6xx 典型 3.3V（1.8–3.6V 按 DS），带 LCD 控制器与 24 位 SD24；AVCC/DVCC 去耦 100nF+10uF，VCORE 电容按 DS；低功耗 LPM0–LPM4 + RTC/定时器/GPIO 唤醒，LCD 在低功耗下可保持显示（按型号）；USB/调试器供电与电池切换防倒灌；混合信号布局模拟/数字地单点汇接，晶振/LCD 走线远离高频噪声；测低功耗断开调试器。",
            "MSP430F6xx 用 Timer_A/Timer_B PWM + 外置 H 桥/舵机驱动；Timer_B 多通道可做多路电机/舵机 PWM；24 位 SD24 可直接测电机相电流/母线电流采样电阻（差分输入，按量程与参考选增益/OSR），配合 PWM 触发同步；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；GPIO 驱动弱必须外置驱动；LCD 与 PWM/ADC 引脚复用需规划。",
            "MSP430F6xx 电池供电：典型 1.8–3.6V，单节锂电经 LDO 或 2×AA/纽扣电池直接供电（按型号）；电池电压可用 ADC12 分压测量（100k/100k + 100nF），电流可用 SD24 差分测采样电阻做库仑计；LCD 低功耗显示适合仪表；低功耗 LPM3/LPM4 + RTC 唤醒；USB 5V 与电池切换防倒灌；充电板/保护板按电池规格选型；测静态电流断开调试器与 LCD 背光。")
    SUPPORT["msp430f6xx"]["dac"] = False


_msp_f6()


def _msp_fr():
    msp_put("msp430fr59",
            "MSP430FR59xx：12 位 ADC12_A（多通道，按型号/封装）＋FRAM 非易失存储（超低功耗）",
            ["P1.0–P1.7（ADC12 通道 A0–A7，按型号）", "P3.0–P3.7（ADC12 通道 A12–A15 等，按封装）", "AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF）", "GND（模拟地就近回流）", "VREF+/VeREF+（外部参考，按型号）", "P1.0（电池分压/光敏采样常用）"],
            ["ADC12CTL0", "ADC12CTL1", "ADC12CTL2", "ADC12CTL3", "ADC12MCTL0", "ADC12MEM0", "ADC12IER0", "FRCTL0"],
            "MSP430FR59xx 为超低功耗 FRAM 系列：ADC12_A 12 位 SAR，通道映射/参考按对应 DS 与 SLAU367；FRAM 替代传统非易失存储，读写功耗低、擦写寿命高，但需注意 FRCTL0 等待周期/写保护与未初始化检测（按 SLAU367）；模拟引脚设 PxSEL 并关闭上下拉；AVCC/DVCC 去耦 100nF+10uF；高阻源增加采样时间或加 100nF；低功耗可用 LPM3/LPM4 + RTC/定时器唤醒，ADC 可在低功耗下由定时器触发。",
            "Timer_A0/Timer_A1/Timer_B0（按型号）PWM 与捕获；低功耗可用 ACLK 驱动 Timer_A/B",
            ["P1.2/TA0.1（PWM 输出）", "P1.6/TA0.1/TA1（按型号/板级）", "P2.1/TA1.1（PWM 输出，按 AF 表）", "P3.0–P3.7（TB0/TA 通道，按封装）", "P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）", "VCC/GND（3.3V 与共地）"],
            ["TA0CTL", "TA0CCTL0", "TA0CCR0", "TA0CCR1", "TA1CTL", "TA1CCR0", "TB0CTL", "TB0CCR0", "TB0CCTL1"],
            "MSP430FR59xx 的 Timer_A0/Timer_A1/Timer_B0（按型号）可输出多路 PWM，Timer_B0 通道多并支持分组/死区（按型号）；频率 = SMCLK/ACLK / (分频 × (CCR0+1))；PxSEL/PxSEL2 与 OUTMOD 按 SLAU367/DS 表；低功耗下可用 ACLK（32kHz）驱动定时器得到低频 PWM（如 50Hz 舵机需按 ACLK 算 CCR0/CCRx 或使用 SMCLK）；引脚与 ADC 复用需规划；GPIO 驱动弱需外置驱动。",
            "MSP430FR59xx 典型 3.3V（1.8–3.6V 按 DS），超低功耗 FRAM 系列；去耦 100nF+10uF，VCORE 电容按 DS；低功耗 LPM3/LPM4/LPM4.5（按型号）电流可到微安/亚微安级，RTC/定时器/GPIO 中断唤醒；FRAM 写入注意等待周期与掉电保护（按 SLAU367）；测低功耗需断开调试器并使用 EnergyTrace/电流表；未用引脚确定电平，模拟/数字地单点汇接。",
            "MSP430FR59xx 用 Timer_A/B PWM + 外置 H 桥/舵机驱动；低功耗场景可用 ACLK 低频 PWM 或 SMCLK 高精度 PWM；GPIO 驱动能力有限，必须外置三极管/MOSFET/H 桥；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器/限位用 P1/P2 中断或 Timer 捕获；电流采样用 ADC12 与定时器/PWM 同步；FRAM 可记录运行日志/参数。",
            "MSP430FR59xx 电池供电：典型 1.8–3.6V，单节锂电经 LDO 或 2×AA/纽扣电池直接供电；电池分压（100k/100k + 100nF）接 ADC12 通道，参考 AVCC 或内部基准按 DS；低功耗 LPM3/LPM4 + RTC 定时唤醒，FRAM 保存电量计/配置参数（掉电不丢）；充电板/保护板按电池规格选型；USB/调试器供电与电池切换防倒灌；测电池续航时断开调试器并关闭板载 LED。")
    SUPPORT["msp430fr59"]["dac"] = False


_msp_fr()

msp_put("msp430-tools",
        "MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；ADC/PWM 寄存器调试与功耗测量",
        ["SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire）", "VCC/DVCC 与 GND（供电与共地）", "AVCC（模拟电源，ADC 参考去耦）", "P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断）", "隔离跳线（LaunchPad 电流测量点）", "串口 TX/RX（UART 日志/调试）"],
        ["SR（LPM 位/GIE）", "PMMCTL0/PMMCTL1", "UCSCTL0–UCSCTL12", "ADC10/ADC12 控制寄存器", "TA0CTL/TA0CCR0", "WDTCTL"],
        "MSP430 工具链：TI MSP430 GCC 14.2（msp430-elf-gcc）+ MSP430Ware DriverLib + CCS 20.x + mspdebug 0.25；下载/调试用 MSP-FET 或 LaunchPad 板载 eZ-FET（SBW 两线：TEST/SBWTCK、RST/NMI/SBWTDIO）；mspdebug 常用 `prog firmware.elf`、`reset`、`md` 读寄存器；低功耗用 EnergyTrace 或隔离跳线 + 电流表测；编译用 -Os 优化，链接脚本按具体型号（G2553/F5529/FR5969 等）选择。",
        "MSP430 工具链 PWM 验证：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测",
        ["PWM 输出引脚（Timer_A/B 输出，按型号）", "SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO）", "VCC/DVCC 与 GND（供电与共地）", "P1/P2 排针（PWM/ADC/中断扩展）", "隔离跳线（LaunchPad 电流测量点）", "串口 TX/RX（日志/调试）"],
        ["TA0CTL", "TA0CCTL0", "TA0CCR0", "TA0CCR1", "TA1CTL", "TB0CTL", "TB0CCR0", "WDTCTL"],
        "MSP430 工具链用于电机控制调试：用 mspdebug/CCS 观察 Timer_A/B 寄存器与 ADC 结果，示波器/逻辑分析仪测 PWM 频率/占空比与死区；用 EnergyTrace 评估不同占空比/睡眠策略功耗；电机功率级仍外置 H 桥/驱动器，调试时用限流电源并共地；修改时钟（SMCLK/ACLK）后重算 PWM 频率与 ADC 采样时间；固件升级/参数可用 FRAM/UART 记录。",
        "MSP430 工具链电源/低功耗调试：mspdebug 烧录后断开调试器（SBW 线会漏电），通过 LaunchPad 隔离跳线串入电流表/EnergyTrace 测 LPM 电流；检查未用 GPIO 电平与外设时钟门控；用 DriverLib 配置 LPM3/LPM4 与 RTC/Timer 唤醒；核对 VCORE/PMMCTL 配置与上电时序。",
        "MSP430 工具链用于电池/低功耗开发：mspdebug 烧录后断开调试器，通过 LaunchPad 隔离跳线串入电流表/EnergyTrace 测 LPM 电流；检查未用 GPIO 电平与外设时钟门控；用 DriverLib 配置 LPM3/LPM4 与 RTC/Timer 唤醒；电池电压采样代码与 ADC 参考/分压匹配；编译 -Os 减小代码体积与漏电时间；保存低功耗测量记录（型号/固件/模式/电流）。",
        "MSP430 工具链电池/充电管理调试：用 mspdebug/CCS 调试 ADC10/ADC12 采样与比较器/PVD 欠压检测，电池分压（100k/100k + 100nF）接 ADC 通道并用万用表校准；用 EnergyTrace 评估 LPM3/LPM4 续航；充电板/保护板按电池规格选型，调试时断开调试器与板载 LED 测静态电流。")

# ===================================================================== Linux 开发板
def linux_put(key, adc_inst, adc_pins, adc_regs, adc_apis, adc_errs, adc_note, pwm_inst, pwm_pins, pwm_regs, pwm_apis, pwm_errs, pwm_note, pwr_note, motor_note, batt_note, pwr_pins=None, pwr_regs=None, motor_pins=None, motor_regs=None, bat_pins=None, bat_regs=None):
    m = SUB[key]
    put(key,
        adc=B(adc_inst, adc_pins, adc_regs, adc_apis, adc_errs, adc_note, _cmds(m, "iio_info | head -40")),
        pwm=B(pwm_inst, pwm_pins, pwm_regs, pwm_apis, pwm_errs, pwm_note, _cmds(m, "ls /sys/class/pwm/")),
        power=B(f"{m['label']} 电源/热管理/低功耗", pwr_pins or ["5V/12V 直流输入（按板卡，电源适配器规格按官方手册）", "3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）", "GND（多排针共地，电机/大电流独立回路单点汇接）", "板载 PMIC/稳压器与电源指示（按板卡）", "散热片/风扇（高负载 SoC 需散热，按板卡）", "RTC 电池/唤醒引脚（按板卡）"], pwr_regs or ["/sys/class/thermal/thermal_zone0/temp", "/sys/class/regulator/regulator.*/name", "/sys/class/hwmon/", "/sys/power/state", "/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor", "rtcwake -m mem -s 60"], ["cat /sys/class/thermal/thermal_zone0/temp", "cat /sys/class/regulator/regulator.*/name", "cat /sys/power/state", ("vcgencmd get_throttled（树莓派）" if key == "rpi" else "cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor"), "dmesg | grep -i -E 'thermal|regulator|brownout'", "rtcwake -m mem -s 60"], ["过热降频/关机（散热不足或环境温度高）", "欠压告警/复位（电源适配器电流不足或线缆压降大）", "5V 排针带大负载导致板卡重启/掉压", "低功耗唤醒失败（唤醒源未配置/固件不支持）", "RTC 时间丢失（RTC 电池未装/未使能）", "PMIC/regulator 配置冲突（设备树节点错误）"], pwr_note, _cmds(m, "cat /sys/class/thermal/thermal_zone0/temp")),
        motor=B(f"{m['label']} 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器", motor_pins or ["40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）", "PWM 通道输出（经 HAT/驱动板到 H 桥）", "H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）", "编码器/限位输入（GPIO + libgpiod 中断）", "电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）", "独立电机电源 5V/12V 与 GND（与板卡共地）"], motor_regs or ["/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}", "/dev/gpiochip0（libgpiod）", "设备树 pwm/gpio 节点", "/sys/class/i2c-dev/", "PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）", "HAT 驱动/overlay 配置"], ["gpiodetect", "gpioinfo", "gpioset", "ls /sys/class/pwm/", "i2cdetect -y 1（HAT/电流传感器）", "systemctl status / dmesg 查看驱动"], ["电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）", "板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）", "H 桥发烫（无死区/续流或电机超流）", "GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突", "PWM 通道/引脚映射与板级引脚图不符", "编码器丢步（无上拉/去抖/中断处理延迟）"], motor_note, _cmds(m, "gpioinfo | head -30")),
        battery=B(f"{m['label']} 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径", bat_pins or ["电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）", "5V/12V 电源输入（适配器或 UPS 输出，按板卡）", "I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）", "电池 B+/B-、保护板 P+/P- 与充电模块接线点", "GPIO 电源按键/充电状态（按 HAT 原理图）", "GND（电池/适配器/板卡共地，单点汇流）"], bat_regs or ["/sys/class/power_supply/*/capacity", "/sys/class/power_supply/*/voltage_now", "/sys/class/power_supply/*/status", "/sys/bus/i2c/devices/", "设备树 battery/power-supply 节点", "/sys/class/thermal/thermal_zone0/temp"], ["cat /sys/class/power_supply/*/capacity", "cat /sys/class/power_supply/*/status", "i2cdetect -y 1", ("vcgencmd get_throttled（树莓派）" if key == "rpi" else "cat /sys/class/power_supply/*/voltage_now"), "dmesg | grep -i -E 'power|battery|ina|ups'", "systemctl status ups 或自定义守护"], ["电量计读数偏差（I2C 地址/分流电阻/校准寄存器）", "充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）", "欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）", "过放损坏（无保护板或欠压关机阈值未实现）", "I2C 总线冲突/地址冲突导致电量计不识别", "关机后 RTC/唤醒未配置导致无法定时开机"], batt_note, _cmds(m, "cat /sys/class/power_supply/*/status")),
        adc_internal=False, dac=False, hrtim=False)


linux_put("rpi",
          "树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）",
          ["40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能）", "外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）", "外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）", "3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）", "GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地）", "板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC）"],
          ["/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw", "外接 MCP3008：spidev / SPI0 通道", "外接 ADS1115：I2C1 地址 0x48–0x4B", "设备树 overlay（dtoverlay=spi0-1cs / i2c_arm）", "/boot/firmware/config.txt", "PGA/采样率配置（ADS1115 配置寄存器，用户态库）"],
          ["启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on", "i2cdetect -y 1 查找 ADS1115 地址", "i2cget/i2cset 读写或 Python adafruit_ads1x15 库", "spidev_test/loopback 或 Python spidev 读 MCP3008", "读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw", "校准：用万用表对比采样值与参考电压/分压比"],
          ["i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）", "SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）", "ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错）", "输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入）", "3V3 排针带载过大导致欠压告警", "板载温度高导致降频影响采样定时"],
          "树莓派 40-pin 排针没有模拟 ADC 输入，必须外接 ADC 模块：MCP3008（SPI，8 通道 10 位）或 ADS1115（I2C，4 通道 16 位，带 PGA）；所有 GPIO 为 3.3V 逻辑且不耐 5V，外部模拟电压经 ADC 前分压并保证不超过 ADC 供电/量程；I2C/SPI 需在 config.txt 启用并重启；外接 ADC 模块 3V3 供电从排针取电需控制电流；模拟地与数字地单点汇接；低采样率用用户态库即可，高速采样注意 Linux 调度抖动。",
          "树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库配置），Pi 5 经 RP1 提供 PWM；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM",
          ["GPIO18（Pin12，PWM0）", "GPIO19（Pin35，PWM1）", "GPIO12/GPIO13（PWM 备用，按板型/内核，需配置）", "PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM）", "GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V）", "GND（Pin6/9/14/20/25/30/34/39）"],
          ["/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}", "/boot/firmware/config.txt（dtoverlay=pwm-2chan 等）", "dtoverlay=pwm,pin=18,func=2 / pwm-2chan", "RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库）", "PCA9685 I2C（i2cdetect -y 1，地址 0x40）", "设备树 pwm 节点与 pinctrl"],
          ["ls /sys/class/pwm/（确认 pwmchip 存在）", "echo 0 > /sys/class/pwm/pwmchip0/export", "配置 period/duty_cycle/enable=1", "gpioinfo 查看 GPIO18/19 占用", "i2cdetect -y 1 查找 PCA9685", "示波器/逻辑分析仪测 GPIO18/19 波形"],
          ["/sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动）", "PWM 无输出（pwm 未 export/enable=0 或引脚被占用）", "占空比/周期写 EINVAL（顺序错或 duty_cycle>period）", "舵机抖动（软件 PWM 受调度影响或 5V 供电不足）", "PCA9685 无输出（I2C 地址/供电/使能位/频率配置错）", "GPIO18/19 与 I2S/其他 overlay 冲突"],
          "树莓派原生 PWM 通道有限：40-pin 常用 GPIO18（PWM0）和 GPIO19（PWM1），需通过 config.txt dtoverlay 启用（如 pwm-2chan/pwm）；启用后先 export 再按 period→duty_cycle→enable 顺序写 sysfs；Pi 5 的 GPIO/PWM 由 RP1 管理，按 Bookworm 新内核与文档配置；多路舵机/电机建议用 PCA9685（I2C，16 路 12 位 PWM，独立 5V 舵机电源并共地）；软件 PWM 受 Linux 调度影响，不适合高频/高精度；GPIO 3.3V 逻辑不能直连 5V 信号。",
          "树莓派电源：Pi 4 用 5V/3A USB-C，Pi 5 用 5V/5A USB-C（PD 兼容）或官方电源，供电不足会触发欠压告警（vcgencmd get_throttled 的 bit0/bit16）；40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电；SoC 负载高时需散热片/风扇，否则过热降频（/sys/class/thermal/thermal_zone0/temp）；PoE HAT 需按板型选配；低功耗可用 shutdown 关机或 rtcwake（支持有限）；USB 外设电流大时需独立供电 Hub。",
          "树莓派（3/4/5/Zero）驱动电机/舵机：用 GPIO18/19 硬件 PWM 或 PCA9685 I2C 扩展，经 TB6612/L298N/DRV8833 等 H 桥驱动电机；电机 VM（5–12V）独立电源，与树莓派共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管；编码器/限位接 GPIO（3.3V 逻辑，注意 5V 编码器需电平转换/分压）；电流采样可用外接 ADC（ADS1115/INA219 I2C）；GPIO 输出电流有限（约 mA 级），绝不能直接驱动电机/继电器；用 libgpiod/gpiozero 控制并做去抖。",
          "树莓派（3/4/5/Zero）电池/UPS：使用 UPS HAT 或 5V 充电模块 + 锂电池组（多节并联需 BMS 保护板与均衡），Pi 5 需 5V/5A 级别供电，电池容量/放电倍率要满足峰值电流；电量计可用 INA219/MAX17048（I2C），通过 /sys/class/power_supply 或用户态库读取；UPS 需在掉电时及时切换并触发安全关机，避免文件系统损坏；充电模块与电池保护板按电池规格选型（过充/过放/过流/温度保护）；禁止无保护直连或反接；低功耗可关机并用 RTC/外部唤醒（树莓派自身定时开机支持有限，需 RTC HAT 或 MCU 辅助）。")

linux_put("rockchip",
          "RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程常见 0–1.8V，按 SoC/板级 DT 与手册核对）；无通用模拟输出 DAC",
          ["SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V）", "VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计）", "AGND/GND（模拟地/数字地单点汇接）", "外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI）", "40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑）", "分压/运放调理电路（输入衰减到 ADC 量程）"],
          ["/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw", "/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale", "驱动：rockchip-saradc", "设备树 stable-adc/io-channels 节点", "IIO 触发/缓冲（按内核配置）", "用户态：iio_info / iio_readdev / libiio"],
          ["iio_info | head -50 查看 SARADC 通道", "cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw", "cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale", "iio_readdev -b 2 iio:device0 voltage0（按 libiio）", "i2cdetect -y 0 外接 ADS1115", "dmesg | grep -i saradc"],
          ["IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）", "SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）", "读数饱和/损坏（输入超过 1.8V 量程或 3.3V）", "通道编号与板级/DT 不对应（in_voltageN 映射错）", "BSP 与 mainline DT 不一致导致通道缺失", "采样率/触发配置错误导致无法连续采样"],
          "Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程常见 0–1.8V（以对应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V；使用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压；DT 中需启用 SARADC 节点与 io-channels 并配置 vref-supply；高阻信号加运放缓冲/100nF；BSP 5.10/6.1 与 mainline 6.6 的 DT 差异需核对；外接多路/高精度可用 ADS1115（I2C）或 MCP3008（SPI）。",
          "RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）",
          ["PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口）", "GPIO 排针（3.3V 逻辑，libgpiod 控制）", "PWM 通道 pwmchipN/pwmX（export 后配置）", "风扇/舵机/背光负载（外置驱动/供电）", "GND（与外部负载共地）", "3V3/5V 电源（仅控制逻辑，功率负载独立供电）"],
          ["/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}", "pwm-rockchip 驱动", "设备树 pwm 节点 + pinctrl（pwmX）", "用户态 sysfs / libgpiod", "overlay/dtbo 配置（按板卡）", "示波器/逻辑分析仪测输出"],
          ["ls /sys/class/pwm/", "echo 0 > /sys/class/pwm/pwmchipN/export", "写 period/duty_cycle/enable=1", "gpioinfo 查看占用与 pinmux", "dtc -I dtb -O dts 查看 pwm 节点", "cat /sys/kernel/debug/pinctrl/*/pinmux-pins"],
          ["/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）", "PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）", "export/写 period 返回 EINVAL（通道不存在/顺序错）", "PWM 频率/占空比不对（时钟分频与 DT 配置）", "舵机抖动（50Hz 周期误差/供电不足）", "BSP 与 mainline PWM 通道编号/极性差异"],
          "Rockchip 板卡的 PWM 通过 pwm-rockchip 驱动与设备树配置，先在板级 DT 中把引脚 pinctrl 设为 pwmX 并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export、写 period（ns）→duty_cycle（≤period）→enable=1；不同板卡的 pwmchip 编号与通道映射不同，用 ls /sys/class/pwm、dtc 反编译 DTB、pinmux-pins 核对；PWM 控制信号 3.3V 逻辑，驱动电机/舵机需外置 H 桥/驱动板并独立供电共地；风扇可用 PWM 或 thermal cooling-device；舵机 50Hz 需 period=20000000ns、duty=500000–2500000ns。",
          "RK3568/RK3566/RK3588 开发板（如 Firefly/Radxa/Orange Pi 5/鲁班猫等）电源：常见 12V/5V DC 适配器，按板卡官方规格选电源（满载峰值电流/瞬态）；SoC 高负载需散热片/风扇，过热会触发 thermal 降频或关机（/sys/class/thermal/thermal_zone*/temp）；板载 PMIC（RK806/RK808 等）由 regulator 框架管理（/sys/class/regulator/）；5V/3V3 排针电流有限，勿给电机/大功率外设供电；空闲功耗较高，可用 cpufreq governor/关闭未用外设/挂起（若支持）；电池/UPS 经 12V/5V 输入需匹配电压与功率。",
          "RK3568/RK3566/RK3588 板卡驱动电机/舵机：用 PWM 子系统输出控制信号（或 USB/I2C 的 PCA9685 HAT）经 TB6612/L298N/DRV8833/BTS7960 等驱动；电机 VM 独立电源（5–24V 按驱动器）并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod 中断/线程读取；电流采样可用 I2C INA219 或外接 ADC；GPIO 驱动能力有限不可直驱电机；高负载时注意 SoC 散热与电源瞬态，避免板卡复位/SD 卡损坏。",
          "RK3568/RK3566/RK3588 板卡电池/UPS：通常使用 12V/5V UPS 模块或 UPS HAT（含锂电池组 + BMS + 电量计 I2C），通过 /sys/class/power_supply 或 I2C（INA219/MAX17048）读取电量/电压/电流；UPS 需在掉电时无缝切换到电池并通知系统安全关机（防止根文件系统损坏）；充电模块与电池组需匹配电压/电流并带过充/过放/过流/温度保护（BMS 均衡）；大功率 RK3588 满载电流大，电池组放电倍率与 DC-DC 模块功率要留裕量；禁止无保护直连或反接；低功耗可关机或用 RTC 唤醒（/sys/class/rtc/rtc0/wakealarm）。")

linux_put("allwinner",
          "全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，常见 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC",
          ["GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点）", "AVCC/VDDA（模拟电源，去耦按参考设计）", "GND（模拟地/数字地单点汇接）", "分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）", "外接 ADC 模块（ADS1115 I2C / MCP3008 SPI）", "40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑）"],
          ["/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw", "/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale", "驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）", "设备树 gpadc/lradc 节点", "用户态 libiio/iio_info", "外接 ADC：i2c-dev/spidev"],
          ["iio_info | head -50 查看 GPADC/LRADC 通道", "cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw", "cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale", "i2cdetect -y 0 外接 ADS1115", "dmesg | grep -i -E 'gpadc|lradc|adc'", "用万用表校准分压比"],
          ["IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）", "ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）", "读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）", "通道编号与板级/DT 不对应", "D1/H3 设备树混用导致外设缺失", "外接 ADC I2C/SPI 未启用或地址/片选错"],
          "全志 H3/H6/A64/D1 的 ADC 类型不同：H3/H6/A64 有 LRADC/GPADC（量程常见 1.1V/1.8V，按 SoC 手册与板级 DT），D1（RISC-V）为 GPADC（按 D1 User Manual 与 mainline/Tina DT）；必须用分压/运放把输入降到量程内，绝不可直连 3.3V/5V；通过 IIO 读取 in_voltageN_raw/scale 并用万用表校准；不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大；多路/高精度建议外接 ADS1115（I2C）或 MCP3008（SPI）。",
          "全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）",
          ["PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC）", "GPIO 排针（3.3V 逻辑，libgpiod 控制）", "PWM 通道 pwmchipN/pwmX（export 后配置）", "舵机/风扇/背光负载（外置驱动/独立供电）", "GND（与外部负载共地）", "3V3/5V 电源（仅控制逻辑，功率负载独立供电）"],
          ["/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}", "pwm-sunxi 驱动", "设备树 pwm 节点 + pinctrl（sunxi-pins）", "用户态 sysfs/libgpiod", "overlay/dtbo（按板卡）", "示波器/逻辑分析仪测输出"],
          ["ls /sys/class/pwm/", "echo 0 > /sys/class/pwm/pwmchipN/export", "写 period/duty_cycle/enable=1", "gpioinfo 查看占用", "dtc -I dtb -O dts 查看 pwm 节点", "cat /sys/kernel/debug/pinctrl/*/pinmux-pins"],
          ["/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）", "PWM 无输出（pinmux 未设 pwmX 或被占用）", "export/写 period 返回 EINVAL（通道不存在/顺序错）", "PWM 频率/占空比不对（时钟/DT 配置）", "D1 使用 H3/H6 的引脚/通道配置导致无输出", "舵机抖动（供电不足/周期误差）"],
          "全志板卡 PWM 通过 pwm-sunxi 与设备树配置，先在 DT 中配置 pinctrl（sunxi-pins 的 function=pwmX）并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export→ period→duty_cycle→enable；H3/H6/A64 与 D1 的 PWM 通道/寄存器基址不同（D1 为 RISC-V，mainline/Tina DT 需分别核对），不要直接套用其他 SoC 的 DT/引脚；控制信号 3.3V 逻辑，电机/舵机需外置驱动并独立供电共地；风扇/背光可按 DT 配置 cooling/backlight；舵机 50Hz 需 period=20000000ns。",
          "全志 H3/H6/A64/D1 板卡（Orange Pi/Pine64/NanoPi/Lichee RV 等）电源：常见 5V DC/USB-C 适配器，按板卡官方规格选电源（Orange Pi/Pine64 高负载峰值电流大）；带 AXP PMIC（AXP209/AXP803/AXP805 等）的板卡由 Linux regulator/power_supply 框架管理，可用 /sys/class/regulator 与 /sys/class/power_supply 查看；SoC 负载高时需散热片/风扇，thermal 会降频（/sys/class/thermal/thermal_zone*/temp）；3V3 排针电流有限，勿给大功率外设供电；D1/Lichee RV 注意 Tina Linux 与 mainline 的差异及默认看门狗；低功耗可 cpufreq/关机/挂起（按板卡支持）。",
          "全志板卡驱动电机/舵机：用 PWM 子系统/pwm-sunxi 输出控制信号（或 I2C PCA9685 HAT）经 TB6612/L298N/DRV8833 等驱动；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器/限位接 GPIO（3.3V 逻辑）用 libgpiod 读取/中断；电流采样用外接 ADC/INA219（I2C）；GPIO 不可直驱电机；D1/Lichee RV 的引脚功能与 H3/H6 不同需按 D1 文档与板级 DT；高负载注意散热与电源瞬态。",
          "全志板卡电池/UPS：Orange Pi/Pine64 等常用 5V UPS 模块或带锂电池的 UPS HAT（含 BMS 保护板与电量计 I2C）；带 AXP PMIC 的板卡可从 /sys/class/power_supply 读取电池电量/电压/充电状态（驱动 axp20x 系列，按内核与 DT）；UPS 掉电切换后应及时安全关机防止文件系统损坏；充电模块与电池组按电压/电流选型并带过充/过放/过流/温度保护（BMS 均衡）；D1/Lichee RV 等无 PMIC 板卡需外接 UPS/电源管理；禁止无保护直连或反接；低功耗可关机/rctwake 或由外部 MCU 定时唤醒。")

linux_put("other-sbc",
          "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 等：ADC 能力差异大——BeagleBone Black 有 8 路 12 位 ADC（1.8V 量程，IIO）；Jetson 40-pin 无原生 ADC（需外接 ADS1115/MCP3008）；OrangePi/NanoPi 部分板卡有 GPADC（按 SoC）；LicheeRV Dock（D1）有 GPADC（按 D1 文档）；其余需外接 ADC",
          ["BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO）", "Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115）", "Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC）", "Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT）", "外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电）", "GND（模拟地/数字地单点汇接，分压到量程内）"],
          ["/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw", "/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale", "BeagleBone：IIO ti_am335x_adc（AIN0–AIN7）", "Jetson：40-pin header + I2C/SPI（外接 ADC）", "设备树 overlay/DT（按板卡）", "用户态 libiio / Python 库"],
          ["iio_info | head -50 查看 ADC 设备与通道", "cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw", "i2cdetect -y 1 查找外接 ADS1115", "cat /sys/kernel/debug/pinctrl/*/pinmux-pins", "dmesg | grep -i -E 'adc|iio|ti_am335x'", "用万用表校准分压比"],
          ["IIO 设备不存在（DT overlay 未加载/驱动未启用）", "BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程）", "Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V）", "外接 ADC I2C/SPI 未启用或地址/片选错", "OrangePi/NanoPi 板型与 DT 不匹配导致引脚错", "采样噪声大（模拟电源去耦不足/地回流/线长）"],
          "其他 Linux 开发板 ADC 差异大：BeagleBone Black 有 8 路 12 位 ADC（AIN0–AIN7，量程最大 1.8V，绝不可接 3.3V/5V，经 IIO 读取）；Jetson 40-pin 无原生 ADC，需外接 ADS1115（I2C）/MCP3008（SPI）；Orange Pi/NanoPi 部分 SoC 有 GPADC（按板型与 DT，量程按 SoC 手册）；Lichee RV Dock（D1）按 D1 文档使用 GPADC；其余板卡外接 ADC。所有模拟输入先分压/运放调理到量程内，模拟地与数字地单点汇接，用万用表校准；不同板卡不可套用其他板卡的 40-pin 定义与引脚号。",
          "BeagleBone 用 EHRPWM + config-pin/overlay；Jetson 40-pin PWM 需 jetson-io.py 配置并用 Jetson.GPIO/sysfs；Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；注意各板 PWM 通道/引脚不同",
          ["BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay）", "Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置）", "Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）", "Lichee RV Dock：D1 PWM 引脚（按 D1 DT）", "外接 PCA9685（I2C，16 路 12 位 PWM）", "GND/3V3/5V（控制逻辑与负载供电分开）"],
          ["/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}", "BeagleBone：config-pin + DT overlay", "Jetson：jetson-io.py / /sys/class/pwm", "pwm-sunxi / pwm-rockchip（按 SoC）", "设备树 pwm 节点 + pinctrl", "PCA9685 I2C（/dev/i2c-N）"],
          ["ls /sys/class/pwm/", "export 通道并写 period/duty_cycle/enable", "BeagleBone：config-pin P9.14 pwm", "Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin", "i2cdetect -y 1 查找 PCA9685", "示波器/逻辑分析仪测输出"],
          ["/sys/class/pwm 为空（DT/overlay 未启用或驱动未加载）", "PWM 无输出（pinmux/config-pin 未配置或被占用）", "Jetson 40-pin PWM 未通过 jetson-io.py 启用", "BeagleBone config-pin 报错（overlay 冲突/服务未装）", "写 period 返回 EINVAL（顺序/通道错）", "舵机抖动（供电不足/周期误差）"],
          "其他 Linux SBC 的 PWM 启用路径不同：BeagleBone Black 需用 config-pin 或 DT overlay 启用 EHRPWM0/1/2 通道；Jetson 40-pin 的 PWM 需用 jetson-io.py 配置（或设备树 overlay）并重启后通过 Jetson.GPIO/sysfs 使用；Orange Pi/NanoPi 用 SoC PWM 驱动（pwm-sunxi/pwm-rockchip）+ DT；Lichee RV Dock（D1）按 D1 DT；多路舵机/电机建议外接 PCA9685（I2C）统一 50Hz 控制并独立供电共地；控制信号 3.3V 逻辑，电机功率级需外置驱动。",
          "其他 Linux SBC 电源：BeagleBone Black 用 5V DC（2A 以上推荐，注意电源插孔极性/尺寸）；Jetson 按模组/载板用官方电源适配器（Jetson Nano/Orin Nano 等电压/电流规格不同，载板可能 12V/19V）；Orange Pi/NanoPi/Lichee RV 按板卡 5V DC/USB-C 规格；带 PMIC 的板卡由 Linux regulator 管理，可查 /sys/class/regulator 与 thermal；SoC 高负载需散热片/风扇，过热降频/关机（thermal_zone）；3V3 排针电流有限，勿给电机/大功率外设供电；Jetson 可用 nvpmodel/jetson_clocks 调功耗模式；低功耗支持因板卡而异（关机/挂起）；UPS/电池接入需匹配输入电压并防倒灌。",
          "其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 配置 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod/Jetson.GPIO 读取；电流采样可用外接 ADC/INA219（I2C）；BeagleBone ADC 为 1.8V 量程，Jetson 无原生 ADC；GPIO 不可直驱电机；高负载注意散热与电源瞬态。",
          "其他 Linux SBC 电池/UPS：BeagleBone 常用 5V UPS Cape/锂电池扩展板（注意 ADC 1.8V 量程与电源路径）；Jetson 用官方/第三方 UPS/电池组（载板电压可能 12V/19V，需匹配功率与接口）；Orange Pi/NanoPi 用 5V UPS 模块/锂电池组（带 BMS 保护板）；Lichee RV Dock 用 5V USB-C 电源/UPS；电量计可用 INA219/MAX17048（I2C）或 /sys/class/power_supply（若 PMIC 支持）；UPS 掉电需触发安全关机防止文件系统损坏；充电模块与电池组按电压/电流/倍率选型并带过充/过放/过流/温度保护；禁止无保护直连或反接；Jetson 功耗高，电池容量与放电倍率需留足裕量。")

linux_put("linux-tools",
          "Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发配置",
          ["IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/", "ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V）", "VDDA/AVCC 模拟电源（去耦 100nF+1uF）", "AGND/GND（模拟地/数字地单点汇接）", "分压/运放调理电路（输入衰减到量程）", "I2C/SPI 外接 ADC（ADS1115/MCP3008）"],
          ["/sys/bus/iio/devices/iio:deviceN/name", "/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw", "/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale", "/sys/bus/iio/devices/iio:deviceN/trigger/current_trigger", "设备树 io-channels/io-channel-cells", "libiio/iio_info 工具"],
          ["cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw", "cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale", "iio_info | head -40", "iio_readdev -u ip:localhost iio:device0 voltage0", "i2cdetect -y 1 查找外接 ADS1115", "dmesg | grep -i -E 'iio|adc|saradc|gpadc'"],
          ["iio_info 找不到设备（驱动未加载/DT 未启用/权限不足）", "读数跳动/饱和（量程/去耦/源阻抗/地回流）", "raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用）", "trigger/buffer 配置错误导致 iio_readdev 无数据", "权限不足（需 root/iio 组或 udev 规则）", "外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置）"],
          "Linux IIO 工具链：先用 `iio_info` 查看设备/通道/scale/trigger，再用 `cat /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` + `in_voltageN_scale` 换算电压（注意单位与符号），连续/高速采样用 `iio_readdev`（libiio）与 trigger/buffer；内核驱动按 SoC（rockchip-saradc、sun4i-gpadc-iio、ti_am335x_adc 等）与 DT 节点；外接 ADS1115/MCP3008 需在 DT overlay 启用 I2C/SPI 并装对应驱动/用户态库；模拟输入必须分压到量程内（BeagleBone 1.8V、Rockchip 常见 1.8V、Allwinner LRADC 1.1V/1.8V 按 SoC），不可直连 3.3V/5V；脚本中做滑动平均/中值滤波与校准。",
          "Linux PWM 工具链：/sys/class/pwm/pwmchipN 下 export、period、duty_cycle、enable；设备树 pwm 节点与 pinctrl；用 dtc/pinctrl 调试；示波器验证频率/占空比",
          ["PWM 通道 /sys/class/pwm/pwmchipN/pwmX/", "PWM 引脚（按板卡/DT，3.3V 逻辑）", "外接驱动/舵机/风扇负载（独立供电共地）", "GND（与负载共地）", "3V3/5V 控制电源（仅逻辑，功率独立）", "PCA9685 I2C 扩展（多路 PWM）"],
          ["/sys/class/pwm/pwmchipN/export", "/sys/class/pwm/pwmchipN/pwmX/period", "/sys/class/pwm/pwmchipN/pwmX/duty_cycle", "/sys/class/pwm/pwmchipN/pwmX/enable", "设备树 pwm 节点/pinctrl", "dtc/fdtdump 查看 DTB"],
          ["ls /sys/class/pwm/", "echo 0 > /sys/class/pwm/pwmchipN/export", "写 period(ns) → duty_cycle(ns) → enable=1", "dtc -I dtb -O dts /boot/dtb/*.dtb | grep -A6 pwm", "cat /sys/kernel/debug/pinctrl/*/pinmux-pins", "示波器/逻辑分析仪测波形"],
          ["/sys/class/pwm 为空（DT pwm 未启用/驱动未加载）", "PWM 无输出（pinmux 未配置/引脚被占用）", "写 period/duty_cycle 返回 EINVAL（顺序/范围错）", "通道编号与 DT/板级不对应", "舵机抖动（50Hz 周期误差/供电不足）", "软件 PWM 受调度影响导致抖动"],
          "Linux PWM 工具链：`ls /sys/class/pwm/` 确认 pwmchip，`echo N > export` 导出通道，按 period（ns）→ duty_cycle（≤period）→ enable=1 顺序写 sysfs；50Hz 舵机 period=20000000ns、duty_cycle=500000–2500000ns；PWM 引脚需在 DT 中配置 pinctrl（pwmX）并启用 pwm 节点，用 dtc 反编译 DTB 与 pinmux-pins 核对；多路/高精度用 PCA9685（I2C）或专用驱动板；控制信号 3.3V 逻辑，电机/舵机功率级独立供电并共地；用逻辑分析仪/示波器验证频率/占空比，不要用用户态 GPIO 软件翻转做高频 PWM。",
          "Linux 电源/热/低功耗工具链：温度看 /sys/class/thermal/thermal_zone*/temp（毫摄氏度）与 cooling_device；电压/电流/功耗看 /sys/class/hwmon/hwmon*/（power1_input、curr1_input、in1_input，按传感器驱动）；regulator 看 /sys/class/regulator/regulator.*/name/state；cpufreq 看 scaling_governor/scaling_cur_freq；树莓派用 vcgencmd get_throttled（bit0 欠压、bit1 频率受限、bit16 欠压曾发生）；挂起/唤醒看 /sys/power/state、mem_sleep 与 rtcwake；dmesg 查 brownout/thermal/regulator 日志；电源适配器与线缆压降是欠压常见原因，排针 5V/3V3 不宜带大负载。",
          "Linux 电机/执行器工具链：用 libgpiod 2.x（gpiodetect/gpioinfo/gpioset/gpiomon）管理 GPIO，注意 1.x 与 2.x 语法不同且引脚可能被 gpio-keys/leds 驱动占用（gpioinfo 看 consumer）；PWM 用 /sys/class/pwm 或设备树 + 驱动；多路舵机/电机用 PCA9685（I2C，i2cdetect 查地址）或专用 HAT；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；GPIO 不可直驱电机/继电器；编码器/限位用 gpiomon/后台线程并有去抖；电流采样用 INA219（I2C）或外接 ADC；高负载注意热与电源瞬态。",
          "Linux 电池/电源工具链：优先用标准 /sys/class/power_supply 接口读取 capacity/status/voltage_now/current_now（PMIC 或电量计驱动支持时）；外接 INA219/MAX17048 等用 I2C（i2cdetect 查地址，用户态库或 i2cget/i2cset，注意 INA219 配置/校准寄存器与分流电阻）；UPS 守护脚本轮询电源状态，掉电时按阈值触发安全关机（systemctl poweroff），防止文件系统损坏；电池组必须带保护板/BMS（过充/过放/过流/温度保护与均衡），充电模块与适配器功率匹配；低功耗可用 rtcwake/关机；热管理看 /sys/class/thermal/thermal_zone*/temp；测试记录充电/放电曲线与切换延迟。",
          pwr_pins=["/sys/class/thermal/thermal_zone*/temp", "/sys/class/hwmon/hwmon*/", "/sys/class/regulator/regulator.*/", "/sys/devices/system/cpu/cpu*/cpufreq/", "/sys/power/state 与 /sys/power/mem_sleep", "RTC /sys/class/rtc/rtc0/wakealarm"],
          pwr_regs=["/sys/class/thermal/thermal_zone0/temp", "/sys/class/hwmon/hwmon0/power1_input", "/sys/class/regulator/regulator.*/name", "/sys/power/state", "rtcwake -m mem -s 60", "dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage'"],
          motor_pins=["/dev/gpiochipN（libgpiod 2.x）", "PWM /sys/class/pwm/pwmchipN", "I2C 总线（PCA9685/INA219，i2cdetect）", "GPIO 排针（3.3V 逻辑，按板级 pinout）", "电机驱动/HAT 与独立 VM 电源", "GND（与板卡/驱动共地）"],
          motor_regs=["gpiodetect", "gpioinfo", "gpioset/gpiomon（libgpiod 2.x）", "/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}", "i2cdetect -y N / i2cget", "设备树 overlay/pinctrl"],
          bat_pins=["/sys/class/power_supply/*/capacity|voltage_now|current_now|status", "I2C 电量计（地址 0x40/0x36 等，按芯片）", "UPS HAT/电源管理 GPIO（电源按键/中断）", "电池 B+/B-、保护板 P+/P- 与充电模块接线点", "5V/12V 电源输入与电池切换路径（按 HAT）", "GND（电池/适配器/板卡共地）"],
          bat_regs=["/sys/class/power_supply/*/capacity", "/sys/class/power_supply/*/status", "/sys/class/power_supply/*/voltage_now", "i2cdetect -y N / i2cget/i2cset", "设备树 power-supply/battery 节点", "/sys/class/thermal/thermal_zone0/temp"])

# ===================================================================== 跨平台子类（生成时与两个真实平台组合）
for _k in ["cross-api", "cross-peripheral", "cross-pin", "cross-toolchain", "cross-error", "cross-wiring", "cross-porting"]:
    # 占位记录：生成器对 cross_platform 子类会用真实平台两两组合后覆盖
    DOM[_k] = {d: B(f"{_k} 跨平台对照（生成时展开为两个真实平台）", [f"{_k} 平台 A 引脚", f"{_k} 平台 B 引脚"], ["跨平台寄存器 A", "跨平台寄存器 B", "跨平台寄存器 C", "跨平台寄存器 D", "跨平台寄存器 E", "跨平台寄存器 F"], ["跨平台 API A", "跨平台 API B", "跨平台 API C", "跨平台 API D", "跨平台 API E", "跨平台 API F"], ["跨平台错误 A", "跨平台错误 B", "跨平台错误 C", "跨平台错误 D", "跨平台错误 E"], f"跨平台 {_k} 以两个真实平台对照生成；核验日期 2026-12-16。", ["echo cross-platform"]) for d in DOMAINS}
    SUPPORT[_k] = {"adc_internal": True, "dac": True, "hrtim": True, "pwm_hw": True}


def combine_dom(a_key, b_key):
    """把两个单平台的 DOM 记录合并为带平台标签的跨平台记录。"""
    A, Bm = DOM[a_key], DOM[b_key]
    la, lb = SUB[a_key]["label"], SUB[b_key]["label"]
    out = {}
    for d in DOMAINS:
        a, b = A[d], Bm[d]
        out[d] = B(
            f"{la} ↔ {lb}：{a['inst']}；{lb}：{b['inst']}",
            [f"{la}：{x}" for x in a["pins"][:4]] + [f"{lb}：{x}" for x in b["pins"][:4]],
            [f"{la}：{x}" for x in a["regs"][:4]] + [f"{lb}：{x}" for x in b["regs"][:4]],
            [f"{la}：{x}" for x in a["apis"][:4]] + [f"{lb}：{x}" for x in b["apis"][:4]],
            [f"{la}：{x}" for x in a["errs"][:3]] + [f"{lb}：{x}" for x in b["errs"][:3]],
            f"{la}：{a['note']}；{lb}：{b['note']}",
            a["cmds"][:3] + b["cmds"][:3],
        )
    return out


# ESP32 跨型号子类占位记录（生成器对 cross_family 用成员两两组合的真实 DOM 覆盖）
if "esp32-cross" not in DOM:
    DOM["esp32-cross"] = {d: B("ESP32 家族跨型号（生成时展开为两个真实型号对照）", ["型号 A 引脚", "型号 B 引脚", "型号 A 外设", "型号 B 外设"], ["型号 A 寄存器", "型号 B 寄存器", "跨型号对照寄存器 1", "跨型号对照寄存器 2", "跨型号对照寄存器 3", "跨型号对照寄存器 4"], ["型号 A API", "型号 B API", "跨型号 API C", "跨型号 API D", "跨型号 API E", "跨型号 API F"], ["跨型号错误 A", "跨型号错误 B", "跨型号错误 C", "跨型号错误 D", "跨型号错误 E"], "ESP32 家族跨型号对照以两个真实型号生成；核验日期 2026-12-16。", ["idf.py --version"]) for d in DOMAINS}
    SUPPORT["esp32-cross"] = {"adc_internal": True, "dac": True, "hrtim": False, "pwm_hw": True}
