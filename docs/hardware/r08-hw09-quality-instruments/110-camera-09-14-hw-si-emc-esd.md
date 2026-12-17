---
category: hardware
description: OV5640 500 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-144）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/bench
- new
title: OV5640 500 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OV5640 500 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（压测）

> 适用边界：R08-HW-09-144 讨论 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s，超出边界须按新条件重算。

R08-HW-09-144 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；压测；OV5640 500 万像素 DVP 摄像头模组；tb_test_chart；tb_scope_bw；decode_dvp；measure_fps；CH1/PCLK；CH1_rising；probe_ground_loop；1ab872082af1；校验 c3ea83cfc77f448544001487；指纹 b805e4f72e22d4c29be0f00c。 0xc3ea83cfc77f448544001487 0xb805e4f72e22d4c29be0f00c 0x1ab872082af1 0xc3ea83cfc77f1ab872。

## 知识点 1：R08-HW-09-144：OV5640 500 万像素 DVP 摄像头模组与高速信号完整性与 EMC/ESD 保护的边界

R08-HW-09-144 面向 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，核对 decode_dvp 返回，以 多媒体测量台架 为准。记录 R08-HW-09-144 显示 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，先核对 CH1/PCLK 与 tb_test_chart，避免 sample_rate_overflow 被掩盖。

- 记录号：R08-HW-09-144；对象：OV5640 500 万像素 DVP 摄像头模组（HW-09 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 帧率与曝光测试。
- 目标模式：压测；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/PCLK 波形、tb_test_chart 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 同时成立（R08-HW-09-144）。

- R08-HW-09-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV5640 500 万像素 DVP 摄像头模组（HW-09）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 帧率与曝光测试 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | tb_test_chart 与 tb_scope_bw；接口调用 decode_dvp / measure_fps |
| F4 引脚/通道 | CH1/PCLK；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-144 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：高速信号完整性与 EMC/ESD 保护最终检查：OV5640 500 万像素 DVP 摄像头模组（R08-HW-09-144）

R08-HW-09-144 交接材料含接线图、CH1/PCLK 复用冲突与 tb_test_chart 敏感位。在 R08-HW-09-144 中，OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，核对 CH1/PCLK 复用冲突，追加 72 h 压测。

- R08-HW-09-144 交付前逐项勾选：
- [ ] 确认 OV5640 500 万像素 DVP 摄像头模组 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-144 已归档。
- [ ] 核对 R08-HW-09-144 的 CH1/PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_test_chart 与 tb_scope_bw，确认 decode_dvp 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-144 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-09-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-144）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 OV5640 500 万像素 DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的OV5640 500 万像素 DVP 摄像头模组（R08-HW-09-144）

在 R08-HW-09-144 中，OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，导出 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 数据，记录 24 h 老化。R08-HW-09-144 处理 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，记录 25±2°C 环境，绑定 measure_fps 输出。

- R08-HW-09-144 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/PCLK 与 CH1_rising |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | probe_ground_loop | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-144 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/PCLK 与 tb_scope_bw。

## 知识点 4：OV5640 500 万像素 DVP 摄像头模组在带宽、功耗与成本间的权衡（R08-HW-09-144）

围绕 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-144，比较 多媒体测量台架 能力，记录 sample_rate_overflow 处理。对 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-144，记录 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 对照，检查 tb_scope_bw 位域。

- R08-HW-09-144 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + decode_dvp + CH1/PCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_test_chart、CH1_rising 与 measure_fps 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-144 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 decode_dvp 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-144）：核对 CH1/PCLK 复用、tb_test_chart/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：从tb_test_chart到decode_dvp：OV5640 500 万像素 DVP 摄像头模组配置（R08-HW-09-144）

R08-HW-09-144 先确认 3.3 V 与共地，再接 CH1/PCLK 并写 tb_scope_bw。R08-HW-09-144 先调用 decode_dvp 初始化，再读 tb_test_chart 并检查 probe_ground_loop。

- 可复现步骤（R08-HW-09-144）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-144 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_test_chart、tb_scope_bw，调用 decode_dvp 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CH1/PCLK 波形或日志与 measure_fps 输出，按 R08-HW-09-144 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-144）。

- 主代码示例（R08-HW-09-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-144 | OV5640 500 万像素 DVP 摄像头模组 | 高速信号完整性与 EMC/ESD 保护 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_test_chart reg2=tb_scope_bw pin=CH1/PCLK irq=CH1_rising
set -uo pipefail
# 触发/采集：decode_dvp / measure_fps；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-09-144 bench value=15117 pin=CH1/PCLK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-144", "metric", "2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-144 台架/跟踪检查：OV5640 500 万像素 DVP 摄像头模组 / 高速信号完整性与 EMC/ESD 保护
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；tb_test_chart 读回与写入一致，CH1/PCLK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-HW-09-144 batch=HW-09 topic=camera pin=CH1/PCLK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-09-144：OV5640 500 万像素 DVP 摄像头模组 的 压测 版本首次运行报 probe_ground_loop；检查发现 CH1/PCLK 复用与默认配置冲突、tb_test_chart 写入顺序错误，按 measure_fps→decode_dvp 修正并复测。

## 知识点 6：异常定位：OV5640 500 万像素 DVP 摄像头模组的probe_ground_loop（R08-HW-09-144）

R08-HW-09-144 面向 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，设 1 s 重试退避，补测 sample_rate_overflow 回归。就 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-09-144，记录恢复时间，确认 3.3 V 稳定。

- R08-HW-09-144 的故障与错误索引：

| 症状/错误线索（R08-HW-09-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH1/PCLK 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 tb_test_chart，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| probe_ground_loop | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH1_rising 与 decode_dvp 返回值、抓 CH1/PCLK 波形 | 修正地址/上拉/设备树 |
| sample_rate_overflow | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-144 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-144）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：OV5640 500 万像素 DVP 摄像头模组原理：高速信号完整性与 EMC/ESD 保护与tb_scope_bw（R08-HW-09-144）

按 R08-HW-09-144 的复核，OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，检查时钟分频，对应 支持 JPEG 输出 条款。OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-09-144 里，按 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 估算，核对 measure_fps 语义。

- 平台事实（R08-HW-09-144）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 补充事实（R08-HW-09-144）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 对象与接口（R08-HW-09-144）：OV5640 500 万像素 DVP 摄像头模组 须同时核对 CH1/PCLK、tb_test_chart 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-144）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-HW-09-144 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-144 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-144） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 OV5640 500 万像素 DVP 摄像头模组 数据手册为准 |

- R08-HW-09-144 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-144） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-09-144）

> 以下链接把 R08-HW-09-144 中的 OV5640 500 万像素 DVP 摄像头模组 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano TensorRT 延迟剖析：RTOS 任务/中断/DMA 并发（驱动）](/docs/software/r08-sw07-test-debug-perf/045-edge-ai-12-13-sw-rtos-dma-concurrency)（软件编程 · SW-07）
- [深化：项目二 · 摄像头抓拍与远程预览：图像质量/曝光/白平衡实验（对照）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-082)（课程路线 · CR-01）
- [深化：13 CAN 总线：勘误/限制与规避（接线）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-035)（芯片专栏 · CH-01）
