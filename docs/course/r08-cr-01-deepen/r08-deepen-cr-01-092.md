---
category: course
description: 《l2 编程模型阶段：第一周计划与日程（进阶）》的Linux/RTOS 综合项目实验：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-01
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
- extra_deepen
title: 深化：l2 编程模型阶段：第一周计划与日程（进阶）：Linux/RTOS 综合项目实验（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# l2 编程模型阶段：第一周计划与日程（进阶）：Linux/RTOS 综合项目实验（对照）

> 记录：CR-01 的 《l2 编程模型阶段：第一周计划与日程（进阶）》 在 Linux/RTOS 综合项目实验上围绕边缘 AI 与模型推理展开，公式、代码、复核表与故障树同页可查。

 索引：course-system-project；Linux/RTOS 综合项目实验；对照；《l2 编程模型阶段：第一周计划与日程（进阶）》；接线检查表；复盘表；完成验收复盘；填写接线检查表；实验板 UART_TX；推理开始触发；内存不足告警；9697f19dd4f8；校验 3c6a6d256e328e6bad014f22；指纹 63a7833160563004d5fffb65。0x3c6a6d256e328e6bad014f22 0x63a7833160563004d5fffb65 0x9697f19dd4f8 0x3c6a6d256e329697f1。

## 知识点 1：Linux/RTOS 综合项目实验落点：《l2 编程模型阶段：第一周计划与日程（进阶）》判定口径

遇到 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验时，对照多媒体课程路线手册，避免验收未通过被掩盖。就 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验而言，区分手册值与台架值，满足 ±5% 容差。

- 记录号：；对象：《l2 编程模型阶段：第一周计划与日程（进阶）》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：第一周按每天固定时段安排环境搭建、基础概念、最小实验和复盘，留出缓冲时间处理驱动与安装问题，避免一开始就陷入复杂项目；在「l2 编程模型阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：Coral Edge TPU 3.92 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.57 M 参数/3.54 MB，内存 1024 MB，带宽 0.604 GB/s，推理 7.55 ms，功耗 2.02 W；libedgetpu，USB 3.0；驱动与系统，l4 课程实验。
- 目标模式：对照；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 UART_TX 波形、接线检查表读回与 3.92 TOPS、7.55 ms、132.45 fps、3.54 MB、2.02 W、1.941 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《l2 编程模型阶段：第一周计划与日程（进阶）》（CR-01）：第一周按每天固定时段安排环境搭建、基础概念、最小实验和复盘，留出缓冲时间处理驱动与安装问题，避免一开始就陷入复杂项目；在「l2 编程模型阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：Coral Edge TPU 3.92 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.57 M 参数/3.54 MB，内存 1024 MB，带宽 0.604 GB/s，推理 7.55 ms，功耗 2.02 W；libedgetpu，USB 3.0；驱动与系统，l4 课程实验 |
| F2 关键条件 | Coral Edge TPU，3.92 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.57 M 参数/3.54 MB，内存 1024 MB，带宽 0.604 GB/s，单帧推理 7.55 ms，功耗 2.02 W |
| F3 寄存器/配置 | 接线检查表与复盘表；接口调用完成验收复盘 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 UART_TX；中断/事件推理开始触发 |
| F5 异常与边界 | 内存不足告警；验收未通过 |
| F6 公式/判据 | 吞吐上限=1000/7.55=132.45 fps；能效=3.92/2.02=1.941 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/7.55 ms=468.9 MB/s（0.469 GB/s），占带宽 77.63%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：《l2 编程模型阶段：第一周计划与日程（进阶）》的Linux/RTOS 综合项目实验

 处理 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验时，固定第一周按每天固定时段安排环境搭建、基础概念、最小实验和复盘，留出缓冲时间处理驱动与安装问题，避免一开始就陷入复杂项目参数，保存课程实验记录表输出。就 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验而言，保留课程实验记录表日志，超时 100 ms。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对实验板 UART_TX 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入接线检查表、复盘表，调用完成验收复盘并立即读回。
4. 以 Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W 条件触发数据流/采集/推理测试，保存实验板 UART_TX 波形或日志与填写接线检查表输出，按记录 3.92 TOPS、7.55 ms、132.45 fps、3.54 MB、2.02 W、1.941 TOPS/W。
5. 注入内存不足告警对应异常，确认推理开始触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 《l2 编程模型阶段：第一周计划与日程（进阶）》 | Linux/RTOS 综合项目实验 | Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=复盘表 pin=实验板 UART_TX irq=推理开始触发
VALUE = 76
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 填写接线检查表；错误：内存不足告警 / 验收未通过；判据：3.92 TOPS、7.55 ms、132.45 fps、3.54 MB、2.02 W、1.941 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("内存不足告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 UART_TX")
    except RuntimeError as e:
        print("", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《l2 编程模型阶段：第一周计划与日程（进阶）》 / Linux/RTOS 综合项目实验
# 期望：Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W；接线检查表 读回与写入一致，实验板 UART_TX 波形/电平正常
# 若失败：先查 复盘表 状态位、内存不足告警 与 验收未通过，再记录 Coral Edge TPU，3.92 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.57 M 参数/3.54 MB，内存 1024 MB，带宽 0.604 GB/s，单帧推理 7.55 ms，功耗 2.02 W
echo "case= batch=CR-01 topic=edge-ai pin=实验板 UART_TX irq=推理开始触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验出现内存不足告警，复现条件 Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W；保存复盘表状态与实验板 UART_TX 波形后排除外围，确认完成验收复盘返回值被忽略，补错误检查后通过。

## 知识点 3：《l2 编程模型阶段：第一周计划与日程（进阶）》放行清单与维护要点

 针对 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验，归档 CSV 与寄存器转储，确认实验板 UART_TX 无冲突。面向 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验，记录 48 h 长稳，复测 Coral Edge TPU/INT8/7.55 ms/2.02 W。

- 交付前逐项勾选：
- [ ] 确认 《l2 编程模型阶段：第一周计划与日程（进阶）》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 UART_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与复盘表，确认完成验收复盘调用成功且无内存不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W 与 3.92 TOPS、7.55 ms、132.45 fps、3.54 MB、2.02 W、1.941 TOPS/W。
- [ ] 完成对照边界测试：5.0 V 拉偏、满载/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《l2 编程模型阶段：第一周计划与日程（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux/RTOS 综合项目实验背后的接线检查表与Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W

按的复核，《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验，用实验板 UART_TX 解释推理开始触发，保留 5% 余量。围绕 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验，确认内存不足告警触发条件，保留 5% 余量。

- 平台事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口：《l2 编程模型阶段：第一周计划与日程（进阶）》 须同时核对实验板 UART_TX、接线检查表与复盘表的读回条件。
- 公式展开：吞吐上限=1000/7.55=132.45 fps；能效=3.92/2.02=1.941 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/7.55 ms=468.9 MB/s（0.469 GB/s），占带宽 77.63%；输入像素=224×224=50176。

- 的公式口径按 Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 Coral Edge TPU 3.92 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽模型 3.54 MB / 内存 1024 MB，带宽 0.604 GB/s，权重流 468.9 MB/s；延迟与功耗单帧 7.55 ms（132.45 fps），2.02 W，能效 1.941 TOPS/W；参数规模 3.57 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 725 mA；具体资源以 《l2 编程模型阶段：第一周计划与日程（进阶）》 数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.92 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.54 MB / 内存 1024 MB，带宽 0.604 GB/s，权重流 468.9 MB/s |
| 延迟与功耗 | 单帧 7.55 ms（132.45 fps），2.02 W，能效 1.941 TOPS/W |
| 参数规模 | 3.57 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 725 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：《l2 编程模型阶段：第一周计划与日程（进阶）》常见失败模式与验收未通过

检查 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验：，先查内存不足告警与验收未通过，查完成验收复盘返回码。出现内存不足告警时，保存复盘表与实验板 UART_TX 波形再隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 UART_TX 存储/时钟异常 | 读回接线检查表，核对完成验收复盘返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 内存不足告警 | tensor arena/内存不足、DMA 缓冲重叠 | 查推理开始触发与内存统计、抓实验板 UART_TX 日志 | 缩小模型/缓冲或改内存布局 |
| 验收未通过 | 量化校准偏差、前后处理不一致、超时 | 记录 3.92 TOPS、7.55 ms、132.45 fps、3.54 MB、2.02 W、1.941 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W 与内存不足告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常内存不足告警与验收未通过；修复前后写回复盘表。

## 知识点 6：移植视角：Linux/RTOS 综合项目实验的另一种实现

遇到 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验时，用 Coral Edge TPU/INT8/7.55 ms/2.02 W 用例回归，以 2026-12-17 为准。在中，《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验，检查推理开始触发语义，对照填写接线检查表能力。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 UART_TX | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 3.92 TOPS、7.55 ms、132.45 fps、3.54 MB、2.02 W、1.941 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、推理开始触发与填写接线检查表语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W 回归完成验收复盘与内存不足告警。

- 兼容提醒：核对实验板 UART_TX 复用、接线检查表/复盘表位域与推理开始触发语义，升级后按同一组用例重跑。

## 知识点 7：《l2 编程模型阶段：第一周计划与日程（进阶）》的Linux/RTOS 综合项目实验实测与复核

 处理 《l2 编程模型阶段：第一周计划与日程（进阶）》 的 Linux/RTOS 综合项目实验时，记录 25±2°C 环境，绑定填写接线检查表输出。的台架记录含课程实验记录表带宽、采样率与 Coral Edge TPU/INT8/7.55 ms/2.02 W。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.57 M 参数，3.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.604 GB/s | 模型占比 0.35%，权重流 468.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.55 ms | 吞吐上限 132.45 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.92 TOPS，2.02 W | 能效 1.941 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 内存不足告警 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 Coral Edge TPU 3.92 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.55 ms、2.02 W 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 UART_TX 与复盘表。

## 交叉链接

> 以下链接把中的 《l2 编程模型阶段：第一周计划与日程（进阶）》 与 Linux/RTOS 综合项目实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADAU1701 SigmaDSP 音频处理器：I2S/TDM 与 PDM 麦克风接口（标定）](/docs/hardware/r08-hw03-audio-hardware/138-audio-17-06-hw-i2s-pdm-interface)（硬件开发 · HW-03）
- [17 STL 容器选型](/docs/software/cpp-basics/17-containers)（软件编程 · SW-05）
- [CH32V307 + I2S MAX98357A：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](/docs/chips/r08-ch06-riscv-domestic/026-audio-04-17-chip-linux-subsystem)（芯片专栏 · CH-06）
- 原页互链：[l2 编程模型阶段：第一周计划与日程（进阶）](/docs/course/cr-01-deepen/128-shenhua-obj03-asp13)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[r08-deepen-cr-01-091](./r08-deepen-cr-01-091.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r08-deepen-cr-01-093](./r08-deepen-cr-01-093.md)
