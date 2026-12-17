---
category: hardware
description: RGB 5.0 英寸 800×480 并口屏的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-140）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/bench
- new
title: RGB 5.0 英寸 800×480 并口屏：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RGB 5.0 英寸 800×480 并口屏：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）

> 实测导向（R08-HW-09-140）：RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 采用 calculated 口径，数值条件为 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236，禁止把计算值当实测。

R08-HW-09-140 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；低功耗；RGB 5.0 英寸 800×480 并口屏；tb_colorimeter；tb_scope_bw；export_csv；capture_frame；CH3/BL_PWM；CH3_falling；sample_rate_overflow；12d7f0508fb1；校验 181ef7953217a3c34047a1e5；指纹 dc71869780ddfb22bcdefec6。 0x181ef7953217a3c34047a1e5 0xdc71869780ddfb22bcdefec6 0x12d7f0508fb1 0x181ef795321712d7f0。

## 知识点 1：RGB 5.0 英寸 800×480 并口屏的RGB 并口与 MIPI DSI/LVDS/eDP：低功耗适用条件（R08-HW-09-140）

遇到 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-09-140，对照 多媒体测量台架 手册，避免 probe_ground_loop 被掩盖。R08-HW-09-140 面向 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 sample_rate_overflow 边界，绑定 export_csv 返回。

- 记录号：R08-HW-09-140；对象：RGB 5.0 英寸 800×480 并口屏（HW-09 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.55 MHz，刷新 58.3 Hz，24 bpp，背光 5 V/259 mA，亮度 380 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；色彩分析仪与亮度均匀性。
- 目标模式：低功耗；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_colorimeter 读回与 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1295 mW、亮度 380 nit 同时成立（R08-HW-09-140）。

- R08-HW-09-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 5.0 英寸 800×480 并口屏（HW-09）：800×480（5 英寸），RGB 时钟 24.55 MHz，刷新 58.3 Hz，24 bpp，背光 5 V/259 mA，亮度 380 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；色彩分析仪与亮度均匀性 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.55 MHz，刷新 58.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.15 ms，原始像素率 67.16 MB/s，像素时钟 24.55 MHz，理论整帧上限 63.9 fps（含消隐前），亮度 380 nit，背光 1295 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_scope_bw；接口调用 export_csv / capture_frame |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.3=17.15 ms；原始像素率=67.16 MB/s；像素时钟 24.55 MHz，理论整帧上限 63.9 fps（含消隐前）；背光功率=5 V×259 mA=1295 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-140 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RGB 5.0 英寸 800×480 并口屏的低功耗台架与判据（R08-HW-09-140）

检查 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-09-140，记录 25±2°C 环境，记录 P95 延迟。检查 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-09-140，做 30 min 稳定性，绑定 capture_frame 输出。

- R08-HW-09-140 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.55 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 CH3_falling |
| 刷新/帧时间 | 58.3 Hz，24 bpp | 帧 1152000 B，帧周期 17.15 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.55 MHz | 67.16 MB/s（帧 1152000 B、17.15 ms/帧、67.16 MB/s、背光 1295 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/259 mA | 1295 mW，380 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-140 的数值口径为 calculated，在 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/BL_PWM 与 tb_scope_bw。

## 知识点 3：对照与取舍：RGB 5.0 英寸 800×480 并口屏的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-09-140）

R08-HW-09-140 面向 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，先对齐 5.0 V 与 CH3/BL_PWM，对照 capture_frame 能力。按 R08-HW-09-140 的复核，RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，用 800×480/RGB 24.55 MHz/58.3 Hz/24 bit 用例回归，以 2026-12-17 为准。

- R08-HW-09-140 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1295 mW、亮度 380 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH3_falling 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-140 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R08-HW-09-140）：核对 CH3/BL_PWM 复用、tb_colorimeter/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与tb_scope_bw（R08-HW-09-140）

记录 R08-HW-09-140 显示 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，设 1 s 重试退避，复测 319 mA。在 R08-HW-09-140 中，RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，验证 sample_rate_overflow 修复效果，确认 5.0 V 稳定。

- R08-HW-09-140 的故障与错误索引：

| 症状/错误线索（R08-HW-09-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 export_csv 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1295 mW、亮度 380 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-140 的边界测试覆盖 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-140）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：从tb_colorimeter到export_csv：RGB 5.0 英寸 800×480 并口屏配置（R08-HW-09-140）

执行 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-09-140 检查 export_csv 返回值与 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1295 mW、亮度 380 nit。在 R08-HW-09-140 中，RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，写 tb_scope_bw 后立即校验，条件固定 800×480/RGB 24.55 MHz/58.3 Hz/24 bit。

- 可复现步骤（R08-HW-09-140）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-140 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 capture_frame 输出，按 R08-HW-09-140 记录 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1295 mW、亮度 380 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-140）。

- 主代码示例（R08-HW-09-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-140 | RGB 5.0 英寸 800×480 并口屏 | RGB 并口与 MIPI DSI/LVDS/eDP | 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_scope_bw pin=CH3/BL_PWM irq=CH3_falling
set -uo pipefail
# 触发/采集：export_csv / capture_frame；错误：sample_rate_overflow / probe_ground_loop
echo "case=R08-HW-09-140 bench value=1152000 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-140", "metric", "帧 1152000 B、17.15 ms、67.16 MB/s、背光 1295 mW、亮度 380 nit")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-140 台架/跟踪检查：RGB 5.0 英寸 800×480 并口屏 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236；tb_colorimeter 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 800×480（5 英寸）RGB，时钟 24.55 MHz，刷新 58.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.15 ms，原始像素率 67.16 MB/s，像素时钟 24.55 MHz，理论整帧上限 63.9 fps（含消隐前），亮度 380 nit，背光 1295 mW
echo "case=R08-HW-09-140 batch=HW-09 topic=display pin=CH3/BL_PWM irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-09-140：低功耗 验证中 RGB 5.0 英寸 800×480 并口屏 触发“sample_rate_overflow”；现场先量 5.0 V 与 CH3/BL_PWM，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_colorimeter 发现配置位未生效，修正后恢复 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236。

## 知识点 6：从tb_colorimeter看RGB 5.0 英寸 800×480 并口屏的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-09-140）

在 R08-HW-09-140 中，RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 RGB 并口 24-bit，FT6236 电容触摸 约束，关注 probe_ground_loop 边界。对 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-140，确认 sample_rate_overflow 触发条件，核对 capture_frame 语义。

- 平台事实（R08-HW-09-140）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-HW-09-140）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-HW-09-140）：RGB 5.0 英寸 800×480 并口屏 须同时核对 CH3/BL_PWM、tb_colorimeter 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-140）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.3=17.15 ms；原始像素率=67.16 MB/s；像素时钟 24.55 MHz，理论整帧上限 63.9 fps（含消隐前）；背光功率=5 V×259 mA=1295 mW。

- R08-HW-09-140 的公式口径按 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-140 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-140） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.55 MHz，刷新 58.3 Hz，原始 67.16 MB/s，帧 1152000 B；背光与亮度 5 V/259 mA（1295 mW），亮度 380 nit；时序与判定 帧周期 17.15 ms，单帧上限由 RGB 24.55 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 319 mA；具体资源以 RGB 5.0 英寸 800×480 并口屏 数据手册为准 |

- R08-HW-09-140 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-140） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.55 MHz，刷新 58.3 Hz，原始 67.16 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/259 mA（1295 mW），亮度 380 nit |
| 时序与判定 | 帧周期 17.15 ms，单帧上限由 RGB 24.55 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 319 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP最终检查：RGB 5.0 英寸 800×480 并口屏（R08-HW-09-140）

RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-09-140 里，核对 800×480/RGB 24.55 MHz/58.3 Hz/24 bit 与 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1295 mW、亮度 380 nit，核对 2026-12-17 来源。R08-HW-09-140 把 800×480/RGB 24.55 MHz/58.3 Hz/24 bit 拉偏与 72 h 压测写入放行条件。

- R08-HW-09-140 交付前逐项勾选：
- [ ] 确认 RGB 5.0 英寸 800×480 并口屏 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-140 已归档。
- [ ] 核对 R08-HW-09-140 的 CH3/BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_scope_bw，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-140 的 800×480 像素、RGB 24.55 MHz、58.3 Hz、24 bit、背光 5 V/259 mA、380 nit、触摸 FT6236 与 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1295 mW、亮度 380 nit。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-09-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-140）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RGB 5.0 英寸 800×480 并口屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-140）

> 以下链接把 R08-HW-09-140 中的 RGB 5.0 英寸 800×480 并口屏 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：01 内建数据类型：RTOS 任务/中断/DMA 并发（驱动）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-020)（软件编程 · SW-06）
- [嵌入式全栈路线·MIPI CSI 与 ISP：学习计划与复盘节奏（故障）](/docs/course/r08-cr04-embedded-fullstack-route/042-camera-07-17-course-study-plan-review)（课程路线 · CR-04）
- [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/033-audio-05-11-chip-power-thermal)（芯片专栏 · CH-03）
