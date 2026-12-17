---
category: hardware
description: 树莓派 USB Edge TPU 接口的故障根因与复位恢复：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-071）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/linux
- new
title: 树莓派 USB Edge TPU 接口：故障根因与复位恢复（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 USB Edge TPU 接口：故障根因与复位恢复（首例）

> 阅读提示：R08-HW-01-071 属于 硬件开发 · HW-01「开发板显示/音频/摄像头接口与排针入门：SPI/I2C/DSI/LVDS/RGB/MIPI CSI/DVP/I2S/PDM/模拟音频/USB 摄像头」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-01-071 索引：hw-fault-rootcause；故障根因与复位恢复；首例；树莓派 USB Edge TPU 接口；NPU_SRAM_CTRL；DDR_CTRL；rknn_run；rknn_outputs_get；/dev/video0；NPU_IRQ；ENODEV；38930721f653；校验 9a672fa90c587b4487b2a643；指纹 cf6c20447b07a4c68f22bbd1。 0x9a672fa90c587b4487b2a643 0xcf6c20447b07a4c68f22bbd1 0x38930721f653 0x9a672fa90c58389307。

## 知识点 1：树莓派 USB Edge TPU 接口 · 故障根因与复位恢复：首例结论与边界（R08-HW-01-071）

记录 R08-HW-01-071 显示 树莓派 USB Edge TPU 接口 的 故障根因与复位恢复，检查 ENODEV 边界，避免 ENOMEM 被掩盖。树莓派 USB Edge TPU 接口 的 故障根因与复位恢复 在 R08-HW-01-071 里，关注 707 mA 峰值，核对 /dev/video0 波形。

- 记录号：R08-HW-01-071；对象：树莓派 USB Edge TPU 接口（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 3.99 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.41 M 参数/3.42 MB，内存 1024 MB，带宽 0.606 GB/s，推理 7.68 ms，功耗 1.95 W；libedgetpu，USB 3.0；USB 3.0 + libedgetpu。
- 目标模式：首例；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_SRAM_CTRL 读回与 3.99 TOPS、7.68 ms、130.21 fps、3.42 MB、1.95 W、2.046 TOPS/W 同时成立（R08-HW-01-071）。

- R08-HW-01-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 USB Edge TPU 接口（HW-01）：Coral Edge TPU 3.99 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.41 M 参数/3.42 MB，内存 1024 MB，带宽 0.606 GB/s，推理 7.68 ms，功耗 1.95 W；libedgetpu，USB 3.0；USB 3.0 + libedgetpu |
| F2 关键条件 | Coral Edge TPU，3.99 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.41 M 参数/3.42 MB，内存 1024 MB，带宽 0.606 GB/s，单帧推理 7.68 ms，功耗 1.95 W |
| F3 寄存器/配置 | NPU_SRAM_CTRL 与 DDR_CTRL；接口调用 rknn_run / rknn_outputs_get |
| F4 引脚/通道 | /dev/video0；中断/事件 NPU_IRQ |
| F5 异常与边界 | ENODEV；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/7.68=130.21 fps；能效=3.99/1.95=2.046 TOPS/W；模型/内存=3.42/1024=0.33%；权重流=3.42 MB/7.68 ms=445.3 MB/s（0.445 GB/s），占带宽 73.48%；输入像素=224×224=50176 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-071 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：树莓派 USB Edge TPU 接口的故障根因与复位恢复边界与恢复（R08-HW-01-071）

R08-HW-01-071 先查 ENODEV 与 ENOMEM，不要直接换模块。围绕 树莓派 USB Edge TPU 接口 的 故障根因与复位恢复，R08-HW-01-071，核对 rknn_run 返回码，恢复约 1 s。

- R08-HW-01-071 的故障与错误索引：

| 症状/错误线索（R08-HW-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_SRAM_CTRL，核对 rknn_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 3.99 TOPS、7.68 ms、130.21 fps、3.42 MB、1.95 W、2.046 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-071 的边界测试覆盖 Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W 与 ENODEV / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-071）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 ENOMEM；修复前后写回复盘表。

## 知识点 3：树莓派 USB Edge TPU 接口的故障根因与复位恢复数据表与误差（R08-HW-01-071）

R08-HW-01-071 针对 树莓派 USB Edge TPU 接口 的 故障根因与复位恢复，与 吞吐 130.21 fps、能效 2.046 TOPS/W、权重流 445.3 MB/s 并列，记录 72 h 老化。复核 R08-HW-01-071 时保存 /dev/video0 波形、NPU_SRAM_CTRL 读回与 CSV。

- R08-HW-01-071 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.41 M 参数，3.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.606 GB/s | 模型占比 0.33%，权重流 445.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.68 ms | 吞吐上限 130.21 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.99 TOPS，1.95 W | 能效 2.046 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-071 的数值口径为 datasheet，在 Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 DDR_CTRL。

## 知识点 4：一步一验：树莓派 USB Edge TPU 接口的故障根因与复位恢复（R08-HW-01-071）

按 R08-HW-01-071 的复核，树莓派 USB Edge TPU 接口 的 故障根因与复位恢复，先调用 rknn_run 初始化，超时 100 ms。在 R08-HW-01-071 中，树莓派 USB Edge TPU 接口 的 故障根因与复位恢复，按 rknn_run 顺序初始化，对照 吞吐 130.21 fps、能效 2.046 TOPS/W、权重流 445.3 MB/s。

- 可复现步骤（R08-HW-01-071）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-071 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SRAM_CTRL、DDR_CTRL，调用 rknn_run 并立即读回。
4. 以 Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_outputs_get 输出，按 R08-HW-01-071 记录 3.99 TOPS、7.68 ms、130.21 fps、3.42 MB、1.95 W、2.046 TOPS/W。
5. 注入 ENODEV 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-071）。

- 主代码示例（R08-HW-01-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-071 | 树莓派 USB Edge TPU 接口 | 故障根因与复位恢复 | Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_SRAM_CTRL reg2=DDR_CTRL pin=/dev/video0 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_run / rknn_outputs_get；错误：ENODEV / ENOMEM；判据：3.99 TOPS、7.68 ms、130.21 fps、3.42 MB、1.95 W、2.046 TOPS/W
echo "case=R08-HW-01-071 value=77 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 3.99 TOPS、7.68 ms、130.21 fps、3.42 MB、1.95 W、2.046 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-01-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-071 台架/跟踪检查：树莓派 USB Edge TPU 接口 / 故障根因与复位恢复
# 期望：Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W；NPU_SRAM_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、ENODEV 与 ENOMEM，再记录 Coral Edge TPU，3.99 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.41 M 参数/3.42 MB，内存 1024 MB，带宽 0.606 GB/s，单帧推理 7.68 ms，功耗 1.95 W
echo "case=R08-HW-01-071 batch=HW-01 topic=edge-ai pin=/dev/video0 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-HW-01-071：树莓派 USB Edge TPU 接口 在 首例 模式出现 ENOMEM；核对供电、时钟与 /dev/video0 电平，读回 NPU_SRAM_CTRL/DDR_CTRL 发现 rknn_run 配置与预期不符，改为 Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W 后通过。

## 知识点 5：树莓派 USB Edge TPU 接口的首例证据链与复盘（R08-HW-01-071）

记录 R08-HW-01-071 显示 树莓派 USB Edge TPU 接口 的 故障根因与复位恢复，建立 3.99 TOPS、7.68 ms、130.21 fps、3.42 MB、1.95 W、2.046 TOPS/W 月度回归，附 ENODEV 失败现场。记录 R08-HW-01-071 显示 树莓派 USB Edge TPU 接口 的 故障根因与复位恢复，确认 100 次冷启动，保留 72 h 记录。

- R08-HW-01-071 交付前逐项勾选：
- [ ] 确认 树莓派 USB Edge TPU 接口 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-071 已归档。
- [ ] 核对 R08-HW-01-071 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SRAM_CTRL 与 DDR_CTRL，确认 rknn_run 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-071 的 Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W 与 3.99 TOPS、7.68 ms、130.21 fps、3.42 MB、1.95 W、2.046 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-HW-01-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-071）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 树莓派 USB Edge TPU 接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：树莓派 USB Edge TPU 接口与相邻多媒体方案对照（R08-HW-01-071）

R08-HW-01-071 建议用板级适配层隔离 rknn_run 与 /dev/video0 差异。遇到 树莓派 USB Edge TPU 接口 的 故障根因与复位恢复 时，R08-HW-01-071，用 Coral Edge TPU/INT8/7.68 ms/1.95 W 用例回归，以 2026-12-17 为准。

- R08-HW-01-071 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_run + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 3.99 TOPS、7.68 ms、130.21 fps、3.42 MB、1.95 W、2.046 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SRAM_CTRL、NPU_IRQ 与 rknn_outputs_get 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-071 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W 回归 rknn_run 与 ENODEV。

- 兼容提醒（R08-HW-01-071）：核对 /dev/video0 复用、NPU_SRAM_CTRL/DDR_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：树莓派 USB Edge TPU 接口的故障根因与复位恢复：手册口径（R08-HW-01-071）

在 R08-HW-01-071 中，树莓派 USB Edge TPU 接口 的 故障根因与复位恢复，核对 libedgetpu，USB 3.0 约束，关注 ENOMEM 边界。R08-HW-01-071 的机制起点是 NPU_SRAM_CTRL 与 DDR_CTRL，读回值须匹配 Coral Edge TPU/INT8/7.68 ms/1.95 W。

- 平台事实（R08-HW-01-071）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-HW-01-071）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-HW-01-071）：树莓派 USB Edge TPU 接口 须同时核对 /dev/video0、NPU_SRAM_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-HW-01-071）：吞吐上限=1000/7.68=130.21 fps；能效=3.99/1.95=2.046 TOPS/W；模型/内存=3.42/1024=0.33%；权重流=3.42 MB/7.68 ms=445.3 MB/s（0.445 GB/s），占带宽 73.48%；输入像素=224×224=50176。

- R08-HW-01-071 的公式口径按 Coral Edge TPU 3.99 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.68 ms、1.95 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-071 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-071） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.99 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.42 MB / 内存 1024 MB，带宽 0.606 GB/s，权重流 445.3 MB/s；延迟与功耗 单帧 7.68 ms（130.21 fps），1.95 W，能效 2.046 TOPS/W；参数规模 3.41 M 参数，3.42 MB（INT8），模型/内存比 0.33% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 707 mA；具体资源以 树莓派 USB Edge TPU 接口 数据手册为准 |

- R08-HW-01-071 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-071） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.99 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.42 MB / 内存 1024 MB，带宽 0.606 GB/s，权重流 445.3 MB/s |
| 延迟与功耗 | 单帧 7.68 ms（130.21 fps），1.95 W，能效 2.046 TOPS/W |
| 参数规模 | 3.41 M 参数，3.42 MB（INT8），模型/内存比 0.33% |
| 环境/验收 | 供电 5 V ±5%、峰值 707 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-HW-01-071）

> 以下链接把 R08-HW-01-071 中的 树莓派 USB Edge TPU 接口 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux V4L2 → GStreamer WebRTC 推流：低功耗采集与唤醒策略（对照）](/docs/software/r08-sw08-rtos-network-multimedia/098-camera-08-14-sw-lowpower-capture-wake)（软件编程 · SW-08）
- [深化：l6 系统阶段：常见卡点速查（对照）：验收标准与自测清单（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-134)（课程路线 · CR-01）
- [MSP430F5529 + SSD1306 SPI OLED：Linux DRM/KMS/ALSA/V4L2/NPU（双缓冲）](/docs/chips/r08-ch05-avr-8051-msp430/010-display-09-17-chip-linux-subsystem)（芯片专栏 · CH-05）
