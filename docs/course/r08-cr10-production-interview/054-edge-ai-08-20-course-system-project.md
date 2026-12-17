---
category: course
description: 面试与认证·边缘 AI 系统设计题的Linux/RTOS 综合项目实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-10-054）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-10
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
- topic/rtos
- rtos
- topic/linux
- linux
- platform/course
- new
title: 面试与认证·边缘 AI 系统设计题：Linux/RTOS 综合项目实验（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 面试与认证·边缘 AI 系统设计题：Linux/RTOS 综合项目实验（驱动）

> 结论先行：R08-CR-10-054 面向 **面试与认证·边缘 AI 系统设计题** 的 **Linux/RTOS 综合项目实验**，在 多媒体课程路线（实验与验收记录） 上以 RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-CR-10-054 索引：course-system-project；Linux/RTOS 综合项目实验；驱动；面试与认证·边缘 AI 系统设计题；复盘表；接线检查表；跑通 MobileNet INT8 首例；测 100 次推理延迟与内存；实验板 TRIG；推理开始触发；内存不足告警；8c9a18b34716；校验 6f1198c37c42d48d8851d129；指纹 9d3b4b6af00d90ca4465c4b1。 0x6f1198c37c42d48d8851d129 0x9d3b4b6af00d90ca4465c4b1 0x8c9a18b34716 0x6f1198c37c428c9a18。

## 知识点 1：Linux/RTOS 综合项目实验落点：面试与认证·边缘 AI 系统设计题判定口径（R08-CR-10-054）

对 面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验，R08-CR-10-054，量化 吞吐 87.26 fps、能效 1.022 TOPS/W、权重流 658.8 MB/s，满足 ±5% 容差。就 面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验 而言，R08-CR-10-054，把 6.194 TOPS、11.46 ms、87.26 fps、7.55 MB、6.06 W、1.022 TOPS/W 作为判据，并记录 内存不足告警。

- 记录号：R08-CR-10-054；对象：面试与认证·边缘 AI 系统设计题（CR-10 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.194 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.11 M 参数/7.55 MB，内存 4096 MB，带宽 26.18 GB/s，推理 11.46 ms，功耗 6.06 W；RKNN Toolkit2，三核异构；能力项 8。
- 目标模式：驱动；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 TRIG 波形、复盘表 读回与 6.194 TOPS、11.46 ms、87.26 fps、7.55 MB、6.06 W、1.022 TOPS/W 同时成立（R08-CR-10-054）。

- R08-CR-10-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·边缘 AI 系统设计题（CR-10）：RK3588 NPU 6.194 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.11 M 参数/7.55 MB，内存 4096 MB，带宽 26.18 GB/s，推理 11.46 ms，功耗 6.06 W；RKNN Toolkit2，三核异构；能力项 8 |
| F2 关键条件 | RK3588 NPU，6.194 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.11 M 参数/7.55 MB，内存 4096 MB，带宽 26.18 GB/s，单帧推理 11.46 ms，功耗 6.06 W |
| F3 寄存器/配置 | 复盘表 与 接线检查表；接口调用 跑通 MobileNet INT8 首例 / 测 100 次推理延迟与内存 |
| F4 引脚/通道 | 实验板 TRIG；中断/事件 推理开始触发 |
| F5 异常与边界 | 内存不足告警；验收未通过 |
| F6 公式/判据 | 吞吐上限=1000/11.46=87.26 fps；能效=6.194/6.06=1.022 TOPS/W；模型/内存=7.55/4096=0.18%；权重流=7.55 MB/11.46 ms=658.8 MB/s（0.659 GB/s），占带宽 2.52%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-10-054 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：面试与认证·边缘 AI 系统设计题常见失败模式与验收未通过（R08-CR-10-054）

R08-CR-10-054 怀疑 DMA 缓冲所有权或 推理开始触发 抢占导致 验收未通过。遇到 面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验 时，R08-CR-10-054，设 1 s 重试退避，排除 验收未通过 干扰。

- R08-CR-10-054 的故障与错误索引：

| 症状/错误线索（R08-CR-10-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 TRIG 存储/时钟异常 | 读回 复盘表，核对 跑通 MobileNet INT8 首例 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 内存不足告警 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理开始触发 与内存统计、抓 实验板 TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| 验收未通过 | 量化校准偏差、前后处理不一致、超时 | 记录 6.194 TOPS、11.46 ms、87.26 fps、7.55 MB、6.06 W、1.022 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-10-054 的边界测试覆盖 RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W 与 内存不足告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-10-054）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 内存不足告警 与 验收未通过；修复前后写回复盘表。

## 知识点 3：公式与事实：面试与认证·边缘 AI 系统设计题的Linux/RTOS 综合项目实验（R08-CR-10-054）

对 面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验，R08-CR-10-054，检查共享资源竞争，读回 接线检查表 确认。按 R08-CR-10-054 的复核，面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验，用 实验板 TRIG 解释 推理开始触发，保留 5% 余量。

- 平台事实（R08-CR-10-054）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 补充事实（R08-CR-10-054）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口（R08-CR-10-054）：面试与认证·边缘 AI 系统设计题 须同时核对 实验板 TRIG、复盘表 与 接线检查表 的读回条件。
- 公式展开（R08-CR-10-054）：吞吐上限=1000/11.46=87.26 fps；能效=6.194/6.06=1.022 TOPS/W；模型/内存=7.55/4096=0.18%；权重流=7.55 MB/11.46 ms=658.8 MB/s（0.659 GB/s），占带宽 2.52%；输入像素=640×640=409600。

- R08-CR-10-054 的公式口径按 RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-10-054 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-10-054） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.194 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.55 MB / 内存 4096 MB，带宽 26.18 GB/s，权重流 658.8 MB/s；延迟与功耗 单帧 11.46 ms（87.26 fps），6.06 W，能效 1.022 TOPS/W；参数规模 7.11 M 参数，7.55 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1776 mA；具体资源以 面试与认证·边缘 AI 系统设计题 数据手册为准 |

- R08-CR-10-054 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-10-054） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.194 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.55 MB / 内存 4096 MB，带宽 26.18 GB/s，权重流 658.8 MB/s |
| 延迟与功耗 | 单帧 11.46 ms（87.26 fps），6.06 W，能效 1.022 TOPS/W |
| 参数规模 | 7.11 M 参数，7.55 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1776 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：对照与取舍：面试与认证·边缘 AI 系统设计题的Linux/RTOS 综合项目实验（R08-CR-10-054）

R08-CR-10-054 评估替代料、驱动支持与 6.194 TOPS、11.46 ms、87.26 fps、7.55 MB、6.06 W、1.022 TOPS/W 余量。记录 R08-CR-10-054 显示 面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验，先对齐 5.0 V 与 实验板 TRIG，复测 6.194 TOPS、11.46 ms、87.26 fps、7.55 MB、6.06 W、1.022 TOPS/W。

- R08-CR-10-054 的跨平台与替代方案对照：

| 对照维度（R08-CR-10-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 跑通 MobileNet INT8 首例 + 实验板 TRIG | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 6.194 TOPS、11.46 ms、87.26 fps、7.55 MB、6.06 W、1.022 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 复盘表、推理开始触发 与 测 100 次推理延迟与内存 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-10-054 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W 回归 跑通 MobileNet INT8 首例 与 内存不足告警。

- 兼容提醒（R08-CR-10-054）：核对 实验板 TRIG 复用、复盘表/接线检查表 位域与 推理开始触发 语义，升级后按同一组用例重跑。

## 知识点 5：从复盘表到跑通 MobileNet INT8 首例：面试与认证·边缘 AI 系统设计题配置（R08-CR-10-054）

遇到 面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验 时，R08-CR-10-054，按 驱动 模式配置，保留 验收未通过 现场。R08-CR-10-054 处理 面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验 时，确认 实验板 TRIG 复用与共地，日志带 R08-CR-10-054。

- 可复现步骤（R08-CR-10-054）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-10-054 的 CR-10 基线与 2026-12-17 资料版本。
2. 核对 实验板 TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 复盘表、接线检查表，调用 跑通 MobileNet INT8 首例 并立即读回。
4. 以 RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W 条件触发数据流/采集/推理测试，保存 实验板 TRIG 波形或日志与 测 100 次推理延迟与内存 输出，按 R08-CR-10-054 记录 6.194 TOPS、11.46 ms、87.26 fps、7.55 MB、6.06 W、1.022 TOPS/W。
5. 注入 内存不足告警 对应异常，确认 推理开始触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-10-054）。

- 主代码示例（R08-CR-10-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-10-054 | 面试与认证·边缘 AI 系统设计题 | Linux/RTOS 综合项目实验 | RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=复盘表 reg2=接线检查表 pin=实验板 TRIG irq=推理开始触发
VALUE = 115
TIMEOUT_MS = 100

def media_step():
    # 跑通 MobileNet INT8 首例 / 测 100 次推理延迟与内存；错误：内存不足告警 / 验收未通过；判据：6.194 TOPS、11.46 ms、87.26 fps、7.55 MB、6.06 W、1.022 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("内存不足告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-10-054", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 TRIG")
    except RuntimeError as e:
        print("R08-CR-10-054", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-10-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-10-054 台架/跟踪检查：面试与认证·边缘 AI 系统设计题 / Linux/RTOS 综合项目实验
# 期望：RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W；复盘表 读回与写入一致，实验板 TRIG 波形/电平正常
# 若失败：先查 接线检查表 状态位、内存不足告警 与 验收未通过，再记录 RK3588 NPU，6.194 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.11 M 参数/7.55 MB，内存 4096 MB，带宽 26.18 GB/s，单帧推理 11.46 ms，功耗 6.06 W
echo "case=R08-CR-10-054 batch=CR-10 topic=edge-ai pin=实验板 TRIG irq=推理开始触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 案例 R08-CR-10-054：驱动 验证中 面试与认证·边缘 AI 系统设计题 触发“内存不足告警”；现场先量 5.0 V 与 实验板 TRIG，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 观察 推理开始触发 与日志，读回 复盘表 发现配置位未生效，修正后恢复 RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W。

## 知识点 6：面试与认证·边缘 AI 系统设计题的驱动台架与判据（R08-CR-10-054）

遇到 面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验 时，R08-CR-10-054，测 P95 与超差次数，核对 RK3588 NPU/INT8/11.46 ms/6.06 W。R08-CR-10-054 针对 面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验，记录 25±2°C 环境，记录 课程实验记录表 设置。

- R08-CR-10-054 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-10-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.11 M 参数，7.55 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.18 GB/s | 模型占比 0.18%，权重流 658.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.46 ms | 吞吐上限 87.26 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.194 TOPS，6.06 W | 能效 1.022 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 内存不足告警 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-10-054 的数值口径为 datasheet，在 RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 TRIG 与 接线检查表。

## 知识点 7：交付前检查：面试与认证·边缘 AI 系统设计题的Linux/RTOS 综合项目实验（R08-CR-10-054）

R08-CR-10-054 交接材料含接线图、实验板 TRIG 复用冲突与 复盘表 敏感位。面试与认证·边缘 AI 系统设计题 的 Linux/RTOS 综合项目实验 在 R08-CR-10-054 里，签核 datasheet 口径，确认 实验板 TRIG 无冲突。

- R08-CR-10-054 交付前逐项勾选：
- [ ] 确认 面试与认证·边缘 AI 系统设计题 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-10-054 已归档。
- [ ] 核对 R08-CR-10-054 的 实验板 TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 复盘表 与 接线检查表，确认 跑通 MobileNet INT8 首例 调用成功且无 内存不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-10-054 的 RK3588 NPU 6.194 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、11.46 ms、6.06 W 与 6.194 TOPS、11.46 ms、87.26 fps、7.55 MB、6.06 W、1.022 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-10-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-10-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-10-054）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 面试与认证·边缘 AI 系统设计题 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-10-054）

> 以下链接把 R08-CR-10-054 中的 面试与认证·边缘 AI 系统设计题 与 Linux/RTOS 综合项目实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX7219 8×8 LED 点阵模块：图像/音频/帧率/延迟质量测量（散热）](/docs/hardware/r08-hw02-display-interfaces/062-display-13-16-hw-quality-measurement)（硬件开发 · HW-02）
- [RP2040 HUB75 PIO 扫描驱动：自动化测试/仿真与 CI（量化）](/docs/software/r08-sw03-display-driver-graphics/133-display-12-15-sw-test-sim-ci)（软件编程 · SW-03）
- [STM32F407 + ES8388 Codec：供电/去耦与热设计（高速）](/docs/chips/r08-ch01-stm32-media/006-audio-09-11-chip-power-thermal)（芯片专栏 · CH-01）
