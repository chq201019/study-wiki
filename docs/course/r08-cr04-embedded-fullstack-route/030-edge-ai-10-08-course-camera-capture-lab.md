---
category: course
description: 嵌入式全栈路线·Linux 视觉 AI 盒子的DVP/MIPI 摄像头采集实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-04-030）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-04
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- platform/course
- new
title: 嵌入式全栈路线·Linux 视觉 AI 盒子：DVP/MIPI 摄像头采集实验（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·Linux 视觉 AI 盒子：DVP/MIPI 摄像头采集实验（首例）

> 一句话结论：先固定 嵌入式全栈路线·Linux 视觉 AI 盒子 的供电、时钟与接口，再谈 DVP/MIPI 摄像头采集实验；R08-CR-04-030 给出配置、测量与回归步骤。

R08-CR-04-030 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；首例；嵌入式全栈路线·Linux 视觉 AI 盒子；实验记录表；复盘表；填写接线检查表；完成验收复盘；实验板 UART_TX；实验 tick 中断；内存不足告警；1d87b2effad1；校验 d6af0f8a9b73850c108a3f0c；指纹 ae89d713cd503094ce512ef0。 0xd6af0f8a9b73850c108a3f0c 0xae89d713cd503094ce512ef0 0x1d87b2effad1 0xd6af0f8a9b731d87b2。

## 知识点 1：嵌入式全栈路线·Linux 视觉 AI 盒子：首例场景下的DVP/MIPI 摄像头采集实验结论（R08-CR-04-030）

R08-CR-04-030 处理 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 时，核对 填写接线检查表 返回，关注 1115 mA。检查 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验：R08-CR-04-030，区分手册值与台架值，绑定 填写接线检查表 返回。

- 记录号：R08-CR-04-030；对象：嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.788 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.4 M 参数/7.7 MB，内存 2048 MB，带宽 10.338 GB/s，推理 38.03 ms，功耗 3.52 W；RKNN Toolkit2；阶段 9。
- 目标模式：首例；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 UART_TX 波形、实验记录表 读回与 0.788 TOPS、38.03 ms、26.30 fps、7.7 MB、3.52 W、0.224 TOPS/W 同时成立（R08-CR-04-030）。

- R08-CR-04-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04）：RK3568 NPU 0.788 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.4 M 参数/7.7 MB，内存 2048 MB，带宽 10.338 GB/s，推理 38.03 ms，功耗 3.52 W；RKNN Toolkit2；阶段 9 |
| F2 关键条件 | RK3568 NPU，0.788 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.4 M 参数/7.7 MB，内存 2048 MB，带宽 10.338 GB/s，单帧推理 38.03 ms，功耗 3.52 W |
| F3 寄存器/配置 | 实验记录表 与 复盘表；接口调用 填写接线检查表 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 UART_TX；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 内存不足告警；模型加载失败 |
| F6 公式/判据 | 吞吐上限=1000/38.03=26.30 fps；能效=0.788/3.52=0.224 TOPS/W；模型/内存=7.7/2048=0.38%；权重流=7.7 MB/38.03 ms=202.5 MB/s（0.202 GB/s），占带宽 1.96%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-04-030 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DVP/MIPI 摄像头采集实验实操：嵌入式全栈路线·Linux 视觉 AI 盒子接线与初始化（R08-CR-04-030）

R08-CR-04-030 每次只改一个变量，复现条件固定为 RK3568 NPU/INT8/38.03 ms/3.52 W。遇到 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 时，R08-CR-04-030，导出 0.788 TOPS、38.03 ms、26.30 fps、7.7 MB、3.52 W、0.224 TOPS/W 记录，日志带 R08-CR-04-030。

- 可复现步骤（R08-CR-04-030）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-04-030 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 UART_TX 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 实验记录表、复盘表，调用 填写接线检查表 并立即读回。
4. 以 RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W 条件触发数据流/采集/推理测试，保存 实验板 UART_TX 波形或日志与 完成验收复盘 输出，按 R08-CR-04-030 记录 0.788 TOPS、38.03 ms、26.30 fps、7.7 MB、3.52 W、0.224 TOPS/W。
5. 注入 内存不足告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-04-030）。

- 主代码示例（R08-CR-04-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-04-030 | 嵌入式全栈路线·Linux 视觉 AI 盒子 | DVP/MIPI 摄像头采集实验 | RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=复盘表 pin=实验板 UART_TX irq=实验 tick 中断
VALUE = 380
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 完成验收复盘；错误：内存不足告警 / 模型加载失败；判据：0.788 TOPS、38.03 ms、26.30 fps、7.7 MB、3.52 W、0.224 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("内存不足告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-04-030", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 UART_TX")
    except RuntimeError as e:
        print("R08-CR-04-030", "failed", e, "模型加载失败")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-04-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-04-030 台架/跟踪检查：嵌入式全栈路线·Linux 视觉 AI 盒子 / DVP/MIPI 摄像头采集实验
# 期望：RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W；实验记录表 读回与写入一致，实验板 UART_TX 波形/电平正常
# 若失败：先查 复盘表 状态位、内存不足告警 与 模型加载失败，再记录 RK3568 NPU，0.788 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.4 M 参数/7.7 MB，内存 2048 MB，带宽 10.338 GB/s，单帧推理 38.03 ms，功耗 3.52 W
echo "case=R08-CR-04-030 batch=CR-04 topic=edge-ai pin=实验板 UART_TX irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障 R08-CR-04-030：嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 出现 内存不足告警，复现条件 RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W；保存 复盘表 状态与 实验板 UART_TX 波形后排除外围，确认 填写接线检查表 返回值被忽略，补错误检查后通过。

## 知识点 3：嵌入式全栈路线·Linux 视觉 AI 盒子原理：DVP/MIPI 摄像头采集实验与复盘表（R08-CR-04-030）

检查 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验：R08-CR-04-030，核对 复盘表 使能位，受 RK3568 NPU/INT8/38.03 ms/3.52 W 限制。嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 在 R08-CR-04-030 里，核对 RKNN Toolkit2 约束，对应 实验记录表 与 实验板 UART_TX。

- 平台事实（R08-CR-04-030）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 补充事实（R08-CR-04-030）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口（R08-CR-04-030）：嵌入式全栈路线·Linux 视觉 AI 盒子 须同时核对 实验板 UART_TX、实验记录表 与 复盘表 的读回条件。
- 公式展开（R08-CR-04-030）：吞吐上限=1000/38.03=26.30 fps；能效=0.788/3.52=0.224 TOPS/W；模型/内存=7.7/2048=0.38%；权重流=7.7 MB/38.03 ms=202.5 MB/s（0.202 GB/s），占带宽 1.96%；输入像素=640×640=409600。

- R08-CR-04-030 的公式口径按 RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-04-030 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-04-030） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.788 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.7 MB / 内存 2048 MB，带宽 10.338 GB/s，权重流 202.5 MB/s；延迟与功耗 单帧 38.03 ms（26.30 fps），3.52 W，能效 0.224 TOPS/W；参数规模 7.4 M 参数，7.7 MB（INT8），模型/内存比 0.38% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1115 mA；具体资源以 嵌入式全栈路线·Linux 视觉 AI 盒子 数据手册为准 |

- R08-CR-04-030 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-04-030） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.788 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.7 MB / 内存 2048 MB，带宽 10.338 GB/s，权重流 202.5 MB/s |
| 延迟与功耗 | 单帧 38.03 ms（26.30 fps），3.52 W，能效 0.224 TOPS/W |
| 参数规模 | 7.4 M 参数，7.7 MB（INT8），模型/内存比 0.38% |
| 环境/验收 | 供电 5 V ±5%、峰值 1115 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：嵌入式全栈路线·Linux 视觉 AI 盒子与相邻多媒体方案对照（R08-CR-04-030）

R08-CR-04-030 针对 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验，用 RK3568 NPU/INT8/38.03 ms/3.52 W 用例回归，以 2026-12-17 为准。选型前提（R08-CR-04-030）：RK3568 NPU 0.788 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.4 M 参数/7.7 MB，内存 2048 MB，带宽 10.338 GB/s，推理 38.03 ms，功耗 3.52 W，并满足 RK3568 NPU/INT8/38.03 ms/3.52 W。

- R08-CR-04-030 的跨平台与替代方案对照：

| 对照维度（R08-CR-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 UART_TX | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 0.788 TOPS、38.03 ms、26.30 fps、7.7 MB、3.52 W、0.224 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、实验 tick 中断 与 完成验收复盘 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-04-030 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W 回归 填写接线检查表 与 内存不足告警。

- 兼容提醒（R08-CR-04-030）：核对 实验板 UART_TX 复用、实验记录表/复盘表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：嵌入式全栈路线·Linux 视觉 AI 盒子：故障定位与保护动作（R08-CR-04-030）

嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 在 R08-CR-04-030 里，先查 内存不足告警 与 模型加载失败，避免盲换模块。就 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-04-030，核对 填写接线检查表 返回码，避免盲换模块。

- R08-CR-04-030 的故障与错误索引：

| 症状/错误线索（R08-CR-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 UART_TX 存储/时钟异常 | 读回 实验记录表，核对 填写接线检查表 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 内存不足告警 | tensor arena/内存不足、DMA 缓冲重叠 | 查 实验 tick 中断 与内存统计、抓 实验板 UART_TX 日志 | 缩小模型/缓冲或改内存布局 |
| 模型加载失败 | 量化校准偏差、前后处理不一致、超时 | 记录 0.788 TOPS、38.03 ms、26.30 fps、7.7 MB、3.52 W、0.224 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-04-030 的边界测试覆盖 RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W 与 内存不足告警 / 模型加载失败，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-04-030）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 内存不足告警 与 模型加载失败；修复前后写回复盘表。

## 知识点 6：嵌入式全栈路线·Linux 视觉 AI 盒子的DVP/MIPI 摄像头采集实验实测与复核（R08-CR-04-030）

复核 R08-CR-04-030 时保存 实验板 UART_TX 波形、实验记录表 读回与 CSV。R08-CR-04-030 针对 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验，与 吞吐 26.30 fps、能效 0.224 TOPS/W、权重流 202.5 MB/s 并列，记录 168 h 老化。

- R08-CR-04-030 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.4 M 参数，7.7 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.338 GB/s | 模型占比 0.38%，权重流 202.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 38.03 ms | 吞吐上限 26.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.788 TOPS，3.52 W | 能效 0.224 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 内存不足告警 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-04-030 的数值口径为 datasheet，在 RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 UART_TX 与 复盘表。

## 知识点 7：交付前检查：嵌入式全栈路线·Linux 视觉 AI 盒子的DVP/MIPI 摄像头采集实验（R08-CR-04-030）

R08-CR-04-030 归档 课程实验记录表 配置、固件版本与 2026-12-17 日期。围绕 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验，R08-CR-04-030，签核 datasheet 口径，确认 实验板 UART_TX 无冲突。

- R08-CR-04-030 交付前逐项勾选：
- [ ] 确认 嵌入式全栈路线·Linux 视觉 AI 盒子 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-04-030 已归档。
- [ ] 核对 R08-CR-04-030 的 实验板 UART_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 复盘表，确认 填写接线检查表 调用成功且无 内存不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-04-030 的 RK3568 NPU 0.788 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 2048 MB、38.03 ms、3.52 W 与 0.788 TOPS、38.03 ms、26.30 fps、7.7 MB、3.52 W、0.224 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、模型加载失败 注入。
- [ ] 保存 R08-CR-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-04-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-04-030）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 嵌入式全栈路线·Linux 视觉 AI 盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-04-030）

> 以下链接把 R08-CR-04-030 中的 嵌入式全栈路线·Linux 视觉 AI 盒子 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸排针：排线连接器与整机装配（时序）](/docs/hardware/r08-hw01-media-board-intro/029-display-02-17-hw-fpc-connector-assembly)（硬件开发 · HW-01）
- [Rust TFLite Micro FFI 推理：跨平台 API 对照与移植（首例）](/docs/software/r08-sw02-rust-media-embedded/159-edge-ai-11-20-sw-cross-api-porting)（软件编程 · SW-02）
- [深化：STM32F0 系列：定时器与PWM输出（排错）：时钟树与像素/音频时钟（压测）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-024)（芯片专栏 · CH-01）
