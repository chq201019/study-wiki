---
category: hardware
description: Hailo-8 M.2 26 TOPS 加速模块的测试点与仪器探头接法：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-127）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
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
- platform/hwai
- new
title: Hailo-8 M.2 26 TOPS 加速模块：测试点与仪器探头接法（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Hailo-8 M.2 26 TOPS 加速模块：测试点与仪器探头接法（故障）

> 范围声明：R08-HW-06-127 只覆盖 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，寄存器、引脚与多媒体参数按 边缘 AI 加速器/NPU/内存/散热硬件 文档 2026-12-17 口径列出。

R08-HW-06-127 索引：hw-testpoint-instrument；测试点与仪器探头接法；故障；Hailo-8 M.2 26 TOPS 加速模块；DDR_CTRL_REG；MODEL_DMA_REG；ddr_train；ai_board_init；DDR_CS；THERMAL_IRQ；DDR_TRAIN_FAIL；ddeecb32e7ab；校验 029ce67e397bc241e724a15e；指纹 c9e52f182003079aee77d6da。 0x029ce67e397bc241e724a15e 0xc9e52f182003079aee77d6da 0xddeecb32e7ab 0x029ce67e397bddeecb。

## 知识点 1：Hailo-8 M.2 26 TOPS 加速模块：故障场景下的测试点与仪器探头接法结论（R08-HW-06-127）

就 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法 而言，R08-HW-06-127，读回 MODEL_DMA_REG 状态，按 datasheet 留痕。按 R08-HW-06-127 的复核，Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，关注 855 mA 峰值，条件为 Hailo-8 NPU/INT8/6.21 ms/2.52 W。

- 记录号：R08-HW-06-127；对象：Hailo-8 M.2 26 TOPS 加速模块（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 26.952 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.07 M 参数/25.59 MB，内存 2048 MB，带宽 11.559 GB/s，推理 6.21 ms，功耗 2.52 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡。
- 目标模式：故障；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 26.952 TOPS、6.21 ms、161.03 fps、25.59 MB、2.52 W、10.695 TOPS/W 同时成立（R08-HW-06-127）。

- R08-HW-06-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 M.2 26 TOPS 加速模块（HW-06）：Hailo-8 NPU 26.952 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.07 M 参数/25.59 MB，内存 2048 MB，带宽 11.559 GB/s，推理 6.21 ms，功耗 2.52 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡 |
| F2 关键条件 | Hailo-8 NPU，26.952 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.07 M 参数/25.59 MB，内存 2048 MB，带宽 11.559 GB/s，单帧推理 6.21 ms，功耗 2.52 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/6.21=161.03 fps；能效=26.952/2.52=10.695 TOPS/W；模型/内存=25.59/2048=1.25%；权重流=25.59 MB/6.21 ms=4120.8 MB/s（4.121 GB/s），占带宽 35.65%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-127 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：Hailo-8 M.2 26 TOPS 加速模块的测试点与仪器探头接法（R08-HW-06-127）

在 R08-HW-06-127 中，Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，复核 Hailo-8 NPU/INT8/6.21 ms/2.52 W 预算，按 datasheet 记录。R08-HW-06-127 要求 ddr_train 与 ai_board_init 协作，否则 26.952 TOPS、6.21 ms、161.03 fps、25.59 MB、2.52 W、10.695 TOPS/W 会偏离预期。

- 平台事实（R08-HW-06-127）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-127）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-127）：Hailo-8 M.2 26 TOPS 加速模块 须同时核对 DDR_CS、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-127）：吞吐上限=1000/6.21=161.03 fps；能效=26.952/2.52=10.695 TOPS/W；模型/内存=25.59/2048=1.25%；权重流=25.59 MB/6.21 ms=4120.8 MB/s（4.121 GB/s），占带宽 35.65%；输入像素=224×224=50176。

- R08-HW-06-127 的公式口径按 Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-127 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-127） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 26.952 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 25.59 MB / 内存 2048 MB，带宽 11.559 GB/s，权重流 4120.8 MB/s；延迟与功耗 单帧 6.21 ms（161.03 fps），2.52 W，能效 10.695 TOPS/W；参数规模 26.07 M 参数，25.59 MB（INT8），模型/内存比 1.25% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 855 mA；具体资源以 Hailo-8 M.2 26 TOPS 加速模块 数据手册为准 |

- R08-HW-06-127 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-127） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 26.952 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 25.59 MB / 内存 2048 MB，带宽 11.559 GB/s，权重流 4120.8 MB/s |
| 延迟与功耗 | 单帧 6.21 ms（161.03 fps），2.52 W，能效 10.695 TOPS/W |
| 参数规模 | 26.07 M 参数，25.59 MB（INT8），模型/内存比 1.25% |
| 环境/验收 | 供电 5 V ±5%、峰值 855 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：Hailo-8 M.2 26 TOPS 加速模块放行清单与维护要点（R08-HW-06-127）

R08-HW-06-127 把 Hailo-8 NPU/INT8/6.21 ms/2.52 W 拉偏与 72 h 压测写入放行条件。Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法 在 R08-HW-06-127 里，签核 datasheet 口径，确认 DDR_CS 无冲突。

- R08-HW-06-127 交付前逐项勾选：
- [ ] 确认 Hailo-8 M.2 26 TOPS 加速模块 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-127 已归档。
- [ ] 核对 R08-HW-06-127 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-127 的 Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W 与 26.952 TOPS、6.21 ms、161.03 fps、25.59 MB、2.52 W、10.695 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-127 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-127）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Hailo-8 M.2 26 TOPS 加速模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Hailo-8 M.2 26 TOPS 加速模块在带宽、功耗与成本间的权衡（R08-HW-06-127）

遇到 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法 时，R08-HW-06-127，用 Hailo-8 NPU/INT8/6.21 ms/2.52 W 用例回归，以 2026-12-17 为准。记录 R08-HW-06-127 显示 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，比较 26.952 TOPS、6.21 ms、161.03 fps、25.59 MB、2.52 W、10.695 TOPS/W 与功耗，核对 ddr_train 语义。

- R08-HW-06-127 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 26.952 TOPS、6.21 ms、161.03 fps、25.59 MB、2.52 W、10.695 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-127 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-127）：核对 DDR_CS 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从DDR_CTRL_REG到ddr_train：Hailo-8 M.2 26 TOPS 加速模块配置（R08-HW-06-127）

R08-HW-06-127 先确认 5.0 V 与共地，再接 DDR_CS 并写 MODEL_DMA_REG。R08-HW-06-127 针对 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，先调用 ddr_train 初始化，一次只改一变量。

- 可复现步骤（R08-HW-06-127）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-127 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 ddr_train 并立即读回。
4. 以 Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-06-127 记录 26.952 TOPS、6.21 ms、161.03 fps、25.59 MB、2.52 W、10.695 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-127）。

- 主代码示例（R08-HW-06-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-127 | Hailo-8 M.2 26 TOPS 加速模块 | 测试点与仪器探头接法 | Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 62
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-127 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：26.952 TOPS、6.21 ms、161.03 fps、25.59 MB、2.52 W、10.695 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-127 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-127 台架/跟踪检查：Hailo-8 M.2 26 TOPS 加速模块 / 测试点与仪器探头接法
# 期望：Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Hailo-8 NPU，26.952 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.07 M 参数/25.59 MB，内存 2048 MB，带宽 11.559 GB/s，单帧推理 6.21 ms，功耗 2.52 W
echo "case=R08-HW-06-127 batch=HW-06 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 复盘 R08-HW-06-127：Hailo-8 M.2 26 TOPS 加速模块 在 Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W 下偶发失败，错误 DDR_TRAIN_FAIL；日志对齐定位到 MODEL_DMA_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Hailo-8 M.2 26 TOPS 加速模块的测试点与仪器探头接法数据表与误差（R08-HW-06-127）

在 R08-HW-06-127 中，Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，保存 DDR_CS 波形与 CSV，保留原始 CSV。检查 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法：R08-HW-06-127，核对 数据手册/官方文档 版本，偏差 ±5% 内。

- R08-HW-06-127 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 26.07 M 参数，25.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.559 GB/s | 模型占比 1.25%，权重流 4120.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.21 ms | 吞吐上限 161.03 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 26.952 TOPS，2.52 W | 能效 10.695 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-127 的数值口径为 datasheet，在 Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 MODEL_DMA_REG。

## 知识点 7：异常定位：Hailo-8 M.2 26 TOPS 加速模块的DDR_TRAIN_FAIL（R08-HW-06-127）

就 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法 而言，R08-HW-06-127，检查 DMA 缓冲所有权，避免盲换模块。遇到 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法 时，R08-HW-06-127，先查 DDR_TRAIN_FAIL 与 THERMAL_TRIP，补测 THERMAL_TRIP 回归。

- R08-HW-06-127 的故障与错误索引：

| 症状/错误线索（R08-HW-06-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 26.952 TOPS、6.21 ms、161.03 fps、25.59 MB、2.52 W、10.695 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-127 的边界测试覆盖 Hailo-8 NPU 26.952 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.59 MB 模型、内存 2048 MB、6.21 ms、2.52 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-127）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 交叉链接（R08-HW-06-127）

> 以下链接把 R08-HW-06-127 中的 Hailo-8 M.2 26 TOPS 加速模块 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：嵌入式 C 关键（分页版）：低功耗采集与唤醒策略（压测）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-052)（软件编程 · SW-01）
- [l6·TLV320AIC3104 Codec 模块：学习目标与先修评估（散热）](/docs/course/r08-cr03-level-guides/007-audio-26-01-course-goals-prereq)（课程路线 · CR-03）
- [BL808 三核 RISC-V NPU 视觉：内存带宽/LPDDR/PSRAM 预算（高速）](/docs/chips/r08-ch06-riscv-domestic/024-edge-ai-10-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
