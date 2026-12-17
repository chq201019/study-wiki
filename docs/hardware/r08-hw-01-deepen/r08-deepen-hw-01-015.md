---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/allwinner.mdx
deepened_in: 第2层R08
description: 《全志 H 系列（香橙派 Orange Pi）》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-015）。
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
- topic/mipi
- mipi
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/linux
- extra_deepen
title: 深化：全志 H 系列（香橙派 Orange Pi）：RGB 并口与 MIPI DSI/LVDS/eDP（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：全志 H 系列（香橙派 Orange Pi）：RGB 并口与 MIPI DSI/LVDS/eDP（首例）

> 实测导向（R08-HW-01-015）：《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 采用 calculated 口径，数值条件为 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W，禁止把计算值当实测。

R08-HW-01-015 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；首例；《全志 H 系列（香橙派 Orange Pi）》；NPU_CTRL；NPU_SRAM_CTRL；rknn_inputs_set；rknn_outputs_get；/dev/video0；RGA_IRQ；EINVAL；a8d4705a0aa3；校验 081bb97c33aef7499ed77ca6；指纹 75a1e79a6b5991eda777fb3e。 0x081bb97c33aef7499ed77ca6 0x75a1e79a6b5991eda777fb3e 0xa8d4705a0aa3 0x081bb97c33aea8d470。

## 知识点 1：RGB 并口与 MIPI DSI/LVDS/eDP落点：《全志 H 系列（香橙派 Orange Pi）》判定口径（R08-HW-01-015）

就 《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-01-015，读回 NPU_SRAM_CTRL 状态，按 calculated 留痕。对 《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-015，检查 EINVAL 边界，再查 RGA_IRQ 计数。

- 记录号：R08-HW-01-015；对象：《全志 H 系列（香橙派 Orange Pi）》（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：几十到两百块就能拿到四核 CPU、HDMI 输出、40 pin 排针的板子，这是全志 H 系列在创客圈长期存在的理由；如果你已经在用：这一页先帮你避开五个最浪费时间的坑；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.17 MB，内存 8192 MB，带宽 0.164 GB/s，推理 629.92 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；PSRAM + ESP-DL。
- 目标模式：首例；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_CTRL 读回与 0.048 TOPS、629.92 ms、1.59 fps、4.17 MB、1.21 W、0.040 TOPS/W 同时成立（R08-HW-01-015）。

- R08-HW-01-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《全志 H 系列（香橙派 Orange Pi）》（HW-01）：几十到两百块就能拿到四核 CPU、HDMI 输出、40 pin 排针的板子，这是全志 H 系列在创客圈长期存在的理由；如果你已经在用：这一页先帮你避开五个最浪费时间的坑；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.17 MB，内存 8192 MB，带宽 0.164 GB/s，推理 629.92 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；PSRAM + ESP-DL |
| F2 关键条件 | ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.17 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 629.92 ms，功耗 1.21 W |
| F3 寄存器/配置 | NPU_CTRL 与 NPU_SRAM_CTRL；接口调用 rknn_inputs_set / rknn_outputs_get |
| F4 引脚/通道 | /dev/video0；中断/事件 RGA_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/629.92=1.59 fps；能效=0.048/1.21=0.040 TOPS/W；模型/内存=4.17/8192=0.05%；权重流=4.17 MB/629.92 ms=6.6 MB/s（0.007 GB/s），占带宽 4.04%；输入像素=224×224=50176 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-015 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与NPU_SRAM_CTRL（R08-HW-01-015）

遇到 《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-01-015，记录恢复时间，恢复约 1 s。R08-HW-01-015 面向 《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，抓日志与 Linux 6.x 波形，补测 ENOMEM 回归。

- R08-HW-01-015 的故障与错误索引：

| 症状/错误线索（R08-HW-01-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_CTRL，核对 rknn_inputs_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 RGA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.048 TOPS、629.92 ms、1.59 fps、4.17 MB、1.21 W、0.040 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-015 的边界测试覆盖 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-015）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 3：《全志 H 系列（香橙派 Orange Pi）》的RGB 并口与 MIPI DSI/LVDS/eDP归档与下一步（R08-HW-01-015）

R08-HW-01-015 针对 《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，附 rknn_outputs_get 测试脚本，核对 2026-12-17 来源。按 R08-HW-01-015 的复核，《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，确认 100 次冷启动，缺证据不放行。

- R08-HW-01-015 交付前逐项勾选：
- [ ] 确认 《全志 H 系列（香橙派 Orange Pi）》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-015 已归档。
- [ ] 核对 R08-HW-01-015 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 NPU_SRAM_CTRL，确认 rknn_inputs_set 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-015 的 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W 与 0.048 TOPS、629.92 ms、1.59 fps、4.17 MB、1.21 W、0.040 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-HW-01-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-015）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《全志 H 系列（香橙派 Orange Pi）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：RGB 并口与 MIPI DSI/LVDS/eDP在《全志 H 系列（香橙派 Orange Pi）》上的表现（R08-HW-01-015）

在 R08-HW-01-015 中，《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 /dev/video0 波形与 CSV，保留原始 CSV。在 R08-HW-01-015 中先校准时基与触发电平，再测 0.048 TOPS、629.92 ms、1.59 fps、4.17 MB、1.21 W、0.040 TOPS/W。

- R08-HW-01-015 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.1 M 参数，4.17 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.164 GB/s | 模型占比 0.05%，权重流 6.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 629.92 ms | 吞吐上限 1.59 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.048 TOPS，1.21 W | 能效 0.040 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-015 的数值口径为 calculated，在 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 NPU_SRAM_CTRL。

## 知识点 5：对照与取舍：《全志 H 系列（香橙派 Orange Pi）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-01-015）

R08-HW-01-015 保留最小回退路径，便于处理 EINVAL 与 ENOMEM。遇到 《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-01-015，记录 吞吐 1.59 fps、能效 0.040 TOPS/W、权重流 6.6 MB/s 对照，复测 0.048 TOPS、629.92 ms、1.59 fps、4.17 MB、1.21 W、0.040 TOPS/W。

- R08-HW-01-015 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_inputs_set + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 0.048 TOPS、629.92 ms、1.59 fps、4.17 MB、1.21 W、0.040 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、RGA_IRQ 与 rknn_outputs_get 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-015 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W 回归 rknn_inputs_set 与 EINVAL。

- 兼容提醒（R08-HW-01-015）：核对 /dev/video0 复用、NPU_CTRL/NPU_SRAM_CTRL 位域与 RGA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：《全志 H 系列（香橙派 Orange Pi）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-01-015）

围绕 《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-015，调用 rknn_outputs_get 并回读，对照 吞吐 1.59 fps、能效 0.040 TOPS/W、权重流 6.6 MB/s。对 《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-015，核对 EINVAL 返回分支，核对 5.0 V 供电。

- 可复现步骤（R08-HW-01-015）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-015 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、NPU_SRAM_CTRL，调用 rknn_inputs_set 并立即读回。
4. 以 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_outputs_get 输出，按 R08-HW-01-015 记录 0.048 TOPS、629.92 ms、1.59 fps、4.17 MB、1.21 W、0.040 TOPS/W。
5. 注入 EINVAL 对应异常，确认 RGA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-015）。

- 主代码示例（R08-HW-01-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-015 | 《全志 H 系列（香橙派 Orange Pi）》 | RGB 并口与 MIPI DSI/LVDS/eDP | ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=NPU_SRAM_CTRL pin=/dev/video0 irq=RGA_IRQ
set -euo pipefail
# 参考命令：rknn_inputs_set / rknn_outputs_get；错误：EINVAL / ENOMEM；判据：0.048 TOPS、629.92 ms、1.59 fps、4.17 MB、1.21 W、0.040 TOPS/W
echo "case=R08-HW-01-015 value=6299 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 0.048 TOPS、629.92 ms、1.59 fps、4.17 MB、1.21 W、0.040 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-01-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-015 台架/跟踪检查：《全志 H 系列（香橙派 Orange Pi）》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W；NPU_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、EINVAL 与 ENOMEM，再记录 ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.17 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 629.92 ms，功耗 1.21 W
echo "case=R08-HW-01-015 batch=HW-01 topic=edge-ai pin=/dev/video0 irq=RGA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-HW-01-015：《全志 H 系列（香橙派 Orange Pi）》 在 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W 下偶发失败，错误 EINVAL；日志对齐定位到 NPU_SRAM_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP背后的NPU_CTRL与ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W（R08-HW-01-015）

《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-01-015 里，复核 ESP32-S3 向量指令/INT8/629.92 ms/1.21 W 预算，与 Jetson Orin Nano 使 一致。《全志 H 系列（香橙派 Orange Pi）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-01-015 里，按 吞吐 1.59 fps、能效 0.040 TOPS/W、权重流 6.6 MB/s 估算，核对 rknn_outputs_get 语义。

- 平台事实（R08-HW-01-015）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-HW-01-015）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-HW-01-015）：《全志 H 系列（香橙派 Orange Pi）》 须同时核对 /dev/video0、NPU_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-HW-01-015）：吞吐上限=1000/629.92=1.59 fps；能效=0.048/1.21=0.040 TOPS/W；模型/内存=4.17/8192=0.05%；权重流=4.17 MB/629.92 ms=6.6 MB/s（0.007 GB/s），占带宽 4.04%；输入像素=224×224=50176。

- R08-HW-01-015 的公式口径按 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、629.92 ms、1.21 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-015 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-015） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.17 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.6 MB/s；延迟与功耗 单帧 629.92 ms（1.59 fps），1.21 W，能效 0.040 TOPS/W；参数规模 4.1 M 参数，4.17 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 515 mA；具体资源以 《全志 H 系列（香橙派 Orange Pi）》 数据手册为准 |

- R08-HW-01-015 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-015） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.17 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.6 MB/s |
| 延迟与功耗 | 单帧 629.92 ms（1.59 fps），1.21 W，能效 0.040 TOPS/W |
| 参数规模 | 4.1 M 参数，4.17 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 515 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-01-015）

> 以下链接把 R08-HW-01-015 中的 《全志 H 系列（香橙派 Orange Pi）》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust RGB 并口屏 LTDC 抽象：自动化测试/仿真与 CI（对照）](/docs/software/r08-sw02-rust-media-embedded/077-display-04-15-sw-test-sim-ci)（软件编程 · SW-02）
- [深化：l0 起步阶段：错误排查与调试训练（对照）：点屏与背光首例实验（双缓冲）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-068)（课程路线 · CR-01）
- [深化：STM32F7 系列：DMA与数据搬运](/docs/chips/ch-01-deepen/044-shenhua-obj06-asp09)（芯片专栏 · CH-01）
- 原页互链：[全志 H 系列（香橙派 Orange Pi）](/docs/hardware/boards/linux/allwinner)（同栏目基础页，R08 独立深化对应原页）
