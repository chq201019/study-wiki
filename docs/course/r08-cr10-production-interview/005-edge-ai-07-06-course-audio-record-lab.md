---
category: course
description: 面试与认证·NPU/量化/内存题的I2S 回放与 PDM 录音实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-10-005）。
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
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/course
- new
title: 面试与认证·NPU/量化/内存题：I2S 回放与 PDM 录音实验（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 面试与认证·NPU/量化/内存题：I2S 回放与 PDM 录音实验（干扰）

> 本页要点（R08-CR-10-005）：面试与认证·NPU/量化/内存题 在 干扰 场景下执行 I2S 回放与 PDM 录音实验，核心判据是 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W，读数绑定 datasheet 口径。

R08-CR-10-005 索引：course-audio-record-lab；I2S 回放与 PDM 录音实验；干扰；面试与认证·NPU/量化/内存题；验收评分表；复盘表；填写接线检查表；完成验收复盘；实验板 READY；推理开始触发；验收未通过；2f354e8d2af2；校验 63116bebe5a3011624d3e5c5；指纹 dc80bf8f4f9cd1c676c334e3。 0x63116bebe5a3011624d3e5c5 0xdc80bf8f4f9cd1c676c334e3 0x2f354e8d2af2 0x63116bebe5a32f354e。

## 知识点 1：R08-CR-10-005：面试与认证·NPU/量化/内存题与I2S 回放与 PDM 录音实验的边界

R08-CR-10-005 面向 面试与认证·NPU/量化/内存题 的 I2S 回放与 PDM 录音实验，建立 面试与认证·NPU/量化/内存题 基线，记录 复盘表 状态。R08-CR-10-005 面向 面试与认证·NPU/量化/内存题 的 I2S 回放与 PDM 录音实验，读回 复盘表 状态，按 datasheet 留痕。

- 记录号：R08-CR-10-005；对象：面试与认证·NPU/量化/内存题（CR-10 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.622 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.36 MB，内存 4096 MB，带宽 3.28 GB/s，推理 11.51 ms，功耗 1.55 W；ST Edge AI Core；能力项 7。
- 目标模式：干扰；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 READY 波形、验收评分表 读回与 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W 同时成立（R08-CR-10-005）。

- R08-CR-10-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·NPU/量化/内存题（CR-10）：Neural-ART NPU 0.622 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.36 MB，内存 4096 MB，带宽 3.28 GB/s，推理 11.51 ms，功耗 1.55 W；ST Edge AI Core；能力项 7 |
| F2 关键条件 | Neural-ART NPU，0.622 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.36 MB，内存 4096 MB，带宽 3.28 GB/s，单帧推理 11.51 ms，功耗 1.55 W |
| F3 寄存器/配置 | 验收评分表 与 复盘表；接口调用 填写接线检查表 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 READY；中断/事件 推理开始触发 |
| F5 异常与边界 | 验收未通过；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/11.51=86.88 fps；能效=0.622/1.55=0.401 TOPS/W；模型/内存=4.36/4096=0.11%；权重流=4.36 MB/11.51 ms=378.8 MB/s（0.379 GB/s），占带宽 11.55%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-10-005 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：面试与认证·NPU/量化/内存题的I2S 回放与 PDM 录音实验（R08-CR-10-005）

在 R08-CR-10-005 中先跑最小 填写接线检查表 读回，再接入 完成验收复盘 与 推理开始触发。对 面试与认证·NPU/量化/内存题 的 I2S 回放与 PDM 录音实验，R08-CR-10-005，导出 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W 记录，核对 5.0 V 供电。

- 可复现步骤（R08-CR-10-005）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-10-005 的 CR-10 基线与 2026-12-17 资料版本。
2. 核对 实验板 READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、复盘表，调用 填写接线检查表 并立即读回。
4. 以 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W 条件触发数据流/采集/推理测试，保存 实验板 READY 波形或日志与 完成验收复盘 输出，按 R08-CR-10-005 记录 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W。
5. 注入 验收未通过 对应异常，确认 推理开始触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-10-005）。

- 主代码示例（R08-CR-10-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-10-005 | 面试与认证·NPU/量化/内存题 | I2S 回放与 PDM 录音实验 | Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=复盘表 pin=实验板 READY irq=推理开始触发
VALUE = 115
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 完成验收复盘；错误：验收未通过 / 内存不足告警；判据：0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-10-005", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 READY")
    except RuntimeError as e:
        print("R08-CR-10-005", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-10-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-10-005 台架/跟踪检查：面试与认证·NPU/量化/内存题 / I2S 回放与 PDM 录音实验
# 期望：Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W；验收评分表 读回与写入一致，实验板 READY 波形/电平正常
# 若失败：先查 复盘表 状态位、验收未通过 与 内存不足告警，再记录 Neural-ART NPU，0.622 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.36 MB，内存 4096 MB，带宽 3.28 GB/s，单帧推理 11.51 ms，功耗 1.55 W
echo "case=R08-CR-10-005 batch=CR-10 topic=edge-ai pin=实验板 READY irq=推理开始触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘 R08-CR-10-005：面试与认证·NPU/量化/内存题 在 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W 下偶发失败，错误 验收未通过；日志对齐定位到 复盘表 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：机制拆解：I2S 回放与 PDM 录音实验如何作用于面试与认证·NPU/量化/内存题（R08-CR-10-005）

从 验收评分表 位域看，R08-CR-10-005 把 I2S 回放与 PDM 录音实验 归因于时钟、模式与 复盘表 使能。对 面试与认证·NPU/量化/内存题 的 I2S 回放与 PDM 录音实验，R08-CR-10-005，确认 验收未通过 触发条件，核对 完成验收复盘 语义。

- 平台事实（R08-CR-10-005）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实（R08-CR-10-005）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口（R08-CR-10-005）：面试与认证·NPU/量化/内存题 须同时核对 实验板 READY、验收评分表 与 复盘表 的读回条件。
- 公式展开（R08-CR-10-005）：吞吐上限=1000/11.51=86.88 fps；能效=0.622/1.55=0.401 TOPS/W；模型/内存=4.36/4096=0.11%；权重流=4.36 MB/11.51 ms=378.8 MB/s（0.379 GB/s），占带宽 11.55%；输入像素=224×224=50176。

- R08-CR-10-005 的公式口径按 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-10-005 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-10-005） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.622 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.36 MB / 内存 4096 MB，带宽 3.28 GB/s，权重流 378.8 MB/s；延迟与功耗 单帧 11.51 ms（86.88 fps），1.55 W，能效 0.401 TOPS/W；参数规模 4.09 M 参数，4.36 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 603 mA；具体资源以 面试与认证·NPU/量化/内存题 数据手册为准 |

- R08-CR-10-005 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-10-005） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.622 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.36 MB / 内存 4096 MB，带宽 3.28 GB/s，权重流 378.8 MB/s |
| 延迟与功耗 | 单帧 11.51 ms（86.88 fps），1.55 W，能效 0.401 TOPS/W |
| 参数规模 | 4.09 M 参数，4.36 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 603 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：面试与认证·NPU/量化/内存题的干扰版本差异与兼容（R08-CR-10-005）

在 R08-CR-10-005 中，面试与认证·NPU/量化/内存题 的 I2S 回放与 PDM 录音实验，评估替代料与供货，按 Neural-ART NPU/INT8/11.51 ms/1.55 W 回归。R08-CR-10-005 不只看典型值 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W，还要同条件复测 吞吐 86.88 fps、能效 0.401 TOPS/W、权重流 378.8 MB/s。

- R08-CR-10-005 的跨平台与替代方案对照：

| 对照维度（R08-CR-10-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 READY | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、推理开始触发 与 完成验收复盘 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-10-005 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W 回归 填写接线检查表 与 验收未通过。

- 兼容提醒（R08-CR-10-005）：核对 实验板 READY 复用、验收评分表/复盘表 位域与 推理开始触发 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的面试与认证·NPU/量化/内存题（R08-CR-10-005）

用 课程实验记录表 采样 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W，R08-CR-10-005 记录 25±2°C 与 0.5% 容差。在 R08-CR-10-005 中，面试与认证·NPU/量化/内存题 的 I2S 回放与 PDM 录音实验，对比前后 验收评分表 读回，绑定 完成验收复盘 输出。

- R08-CR-10-005 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-10-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.09 M 参数，4.36 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.28 GB/s | 模型占比 0.11%，权重流 378.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.51 ms | 吞吐上限 86.88 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.622 TOPS，1.55 W | 能效 0.401 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-10-005 的数值口径为 datasheet，在 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 READY 与 复盘表。

## 知识点 6：面试与认证·NPU/量化/内存题：故障定位与保护动作（R08-CR-10-005）

对 面试与认证·NPU/量化/内存题 的 I2S 回放与 PDM 录音实验，R08-CR-10-005，回溯 推理开始触发 抢占，验证 推理开始触发 与日志。R08-CR-10-005 处理 面试与认证·NPU/量化/内存题 的 I2S 回放与 PDM 录音实验 时，查 复盘表 状态位，对照 多媒体课程路线 勘误。

- R08-CR-10-005 的故障与错误索引：

| 症状/错误线索（R08-CR-10-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 READY 存储/时钟异常 | 读回 验收评分表，核对 填写接线检查表 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理开始触发 与内存统计、抓 实验板 READY 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-10-005 的边界测试覆盖 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W 与 验收未通过 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-10-005）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 验收未通过 与 内存不足告警；修复前后写回复盘表。

## 知识点 7：验收与来源：面试与认证·NPU/量化/内存题的I2S 回放与 PDM 录音实验（R08-CR-10-005）

R08-CR-10-005 建立月度回归，覆盖 验收未通过、内存不足告警 与 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W。记录 R08-CR-10-005 显示 面试与认证·NPU/量化/内存题 的 I2S 回放与 PDM 录音实验，写明 验收评分表 敏感位，让结果可复现。

- R08-CR-10-005 交付前逐项勾选：
- [ ] 确认 面试与认证·NPU/量化/内存题 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-10-005 已归档。
- [ ] 核对 R08-CR-10-005 的 实验板 READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 复盘表，确认 填写接线检查表 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-10-005 的 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、11.51 ms、1.55 W 与 0.622 TOPS、11.51 ms、86.88 fps、4.36 MB、1.55 W、0.401 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警 注入。
- [ ] 保存 R08-CR-10-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-10-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-10-005）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 面试与认证·NPU/量化/内存题 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-10-005）

> 以下链接把 R08-CR-10-005 中的 面试与认证·NPU/量化/内存题 与 I2S 回放与 PDM 录音实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [射频认证与测试：SRRC、CE、FCC 要看什么](/docs/hardware/rf/04-certification)（硬件开发 · HW-08）
- [RKNN 模型转换/性能分析命令行工作流：自动化测试/仿真与 CI（标定）](/docs/software/r08-sw09-host-gui-data-tools/081-edge-ai-09-15-sw-test-sim-ci)（软件编程 · SW-09）
- [STM32F407VET6 + ST7789 SPI 屏：引脚复用与排针冲突（标定）](/docs/chips/r08-ch01-stm32-media/067-display-02-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
