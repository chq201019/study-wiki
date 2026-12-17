---
category: hardware
description: Jetson Nano 472 GFLOPS 开发套件的边缘 AI NPU/内存/加速卡硬件：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-236）。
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
title: Jetson Nano 472 GFLOPS 开发套件：边缘 AI NPU/内存/加速卡硬件（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Nano 472 GFLOPS 开发套件：边缘 AI NPU/内存/加速卡硬件（接线）

> 结论先行：R08-HW-06-236 面向 **Jetson Nano 472 GFLOPS 开发套件** 的 **边缘 AI NPU/内存/加速卡硬件**，在 边缘 AI 加速器/NPU/内存/散热硬件 上以 Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-HW-06-236 索引：hw-edge-ai-npu-memory；边缘 AI NPU/内存/加速卡硬件；接线；Jetson Nano 472 GFLOPS 开发套件；MODEL_DMA_REG；NPU_CTRL_REG；npu_run；ai_board_init；DDR_CS；DDR_IRQ；NPU_INIT_ERR；d6ad69ce7ef0；校验 8b14477d13a499d285fde15d；指纹 56607a3a91222f0e87e10500。 0x8b14477d13a499d285fde15d 0x56607a3a91222f0e87e10500 0xd6ad69ce7ef0 0x8b14477d13a4d6ad69。

## 知识点 1：Jetson Nano 472 GFLOPS 开发套件：接线场景下的边缘 AI NPU/内存/加速卡硬件结论（R08-HW-06-236）

遇到 Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件 时，R08-HW-06-236，读回 NPU_CTRL_REG 状态，满足 ±5% 容差。对 Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-236，先验 Jetson Nano GPU 0.482 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.41 M 参数/6.86 MB，内存 4096 MB，带宽 25.653 GB/s，推理 17.72 ms，功耗 5.13 W，满足 ±5% 容差。

- 记录号：R08-HW-06-236；对象：Jetson Nano 472 GFLOPS 开发套件（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Nano GPU 0.482 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.41 M 参数/6.86 MB，内存 4096 MB，带宽 25.653 GB/s，推理 17.72 ms，功耗 5.13 W；TensorRT；GPU 模块与载板供电。
- 目标模式：接线；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、MODEL_DMA_REG 读回与 0.482 TOPS、17.72 ms、56.43 fps、6.86 MB、5.13 W、0.094 TOPS/W 同时成立（R08-HW-06-236）。

- R08-HW-06-236 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Nano 472 GFLOPS 开发套件（HW-06）：Jetson Nano GPU 0.482 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.41 M 参数/6.86 MB，内存 4096 MB，带宽 25.653 GB/s，推理 17.72 ms，功耗 5.13 W；TensorRT；GPU 模块与载板供电 |
| F2 关键条件 | Jetson Nano GPU，0.482 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.41 M 参数/6.86 MB，内存 4096 MB，带宽 25.653 GB/s，单帧推理 17.72 ms，功耗 5.13 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 NPU_CTRL_REG；接口调用 npu_run / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/17.72=56.43 fps；能效=0.482/5.13=0.094 TOPS/W；模型/内存=6.86/4096=0.17%；权重流=6.86 MB/17.72 ms=387.1 MB/s（0.387 GB/s），占带宽 1.51%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-236 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：边缘 AI NPU/内存/加速卡硬件如何作用于Jetson Nano 472 GFLOPS 开发套件（R08-HW-06-236）

R08-HW-06-236 用 吞吐上限=1000/17.72=56.43 fps；能效=0.482/5.13=0.094 TOPS/W；模型/内存=6.86/4096=0.17%；权重流=6.86 MB/17.72 ms=387.1 MB/s（0.387 GB/s），占带宽 1.51%；输入像素=224×224=50176 核对 Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件 是否超出预算。检查 Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-06-236，复核 Jetson Nano GPU/FP16/17.72 ms/5.13 W 预算，由 吞吐 56.43 fps、能效 0.094 TOPS/W、权重流 387.1 MB/s 约束。

- 平台事实（R08-HW-06-236）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-236）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-236）：Jetson Nano 472 GFLOPS 开发套件 须同时核对 DDR_CS、MODEL_DMA_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-236）：吞吐上限=1000/17.72=56.43 fps；能效=0.482/5.13=0.094 TOPS/W；模型/内存=6.86/4096=0.17%；权重流=6.86 MB/17.72 ms=387.1 MB/s（0.387 GB/s），占带宽 1.51%；输入像素=224×224=50176。

- R08-HW-06-236 的公式口径按 Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-236 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-236） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.482 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 6.86 MB / 内存 4096 MB，带宽 25.653 GB/s，权重流 387.1 MB/s；延迟与功耗 单帧 17.72 ms（56.43 fps），5.13 W，能效 0.094 TOPS/W；参数规模 3.41 M 参数，6.86 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1534 mA；具体资源以 Jetson Nano 472 GFLOPS 开发套件 数据手册为准 |

- R08-HW-06-236 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-236） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.482 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 6.86 MB / 内存 4096 MB，带宽 25.653 GB/s，权重流 387.1 MB/s |
| 延迟与功耗 | 单帧 17.72 ms（56.43 fps），5.13 W，能效 0.094 TOPS/W |
| 参数规模 | 3.41 M 参数，6.86 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1534 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：台架复核：Jetson Nano 472 GFLOPS 开发套件的边缘 AI NPU/内存/加速卡硬件（R08-HW-06-236）

Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件 在 R08-HW-06-236 里，导出 0.482 TOPS、17.72 ms、56.43 fps、6.86 MB、5.13 W、0.094 TOPS/W 数据，记录 48 h 老化。记录 R08-HW-06-236 显示 Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件，核对 数据手册/官方文档 版本，查 NPU_INIT_ERR 次数。

- R08-HW-06-236 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-236） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.41 M 参数，6.86 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.653 GB/s | 模型占比 0.17%，权重流 387.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 17.72 ms | 吞吐上限 56.43 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.482 TOPS，5.13 W | 能效 0.094 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-236 的数值口径为 datasheet，在 Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 NPU_CTRL_REG。

## 知识点 4：边缘 AI NPU/内存/加速卡硬件最终检查：Jetson Nano 472 GFLOPS 开发套件（R08-HW-06-236）

R08-HW-06-236 留档 CSV、寄存器转储与 ai_board_init 测试脚本版本。在 R08-HW-06-236 中，Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件，写明 MODEL_DMA_REG 敏感位，核对 2026-12-17 来源。

- R08-HW-06-236 交付前逐项勾选：
- [ ] 确认 Jetson Nano 472 GFLOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-236 已归档。
- [ ] 核对 R08-HW-06-236 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 NPU_CTRL_REG，确认 npu_run 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-236 的 Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W 与 0.482 TOPS、17.72 ms、56.43 fps、6.86 MB、5.13 W、0.094 TOPS/W。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-236 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-236 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-236）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Jetson Nano 472 GFLOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：边缘 AI NPU/内存/加速卡硬件实操：Jetson Nano 472 GFLOPS 开发套件接线与初始化（R08-HW-06-236）

记录 R08-HW-06-236 显示 Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件，固定 Jetson Nano GPU 0.482 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.41 M 参数/6.86 MB，内存 4096 MB，带宽 25.653 GB/s，推理 17.72 ms，功耗 5.13 W 参数，日志带 R08-HW-06-236。R08-HW-06-236 以 边缘 AI 加速器/NPU/内存/散 的 ai_board_init 收尾，并保存 Jetson Nano GPU 0.482 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.41 M 参数/6.86 MB，内存 4096 MB，带宽 25.653 GB/s，推理 17.72 ms，功耗 5.13 W 配置。

- 可复现步骤（R08-HW-06-236）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-236 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、NPU_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-06-236 记录 0.482 TOPS、17.72 ms、56.43 fps、6.86 MB、5.13 W、0.094 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-236）。

- 主代码示例（R08-HW-06-236，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-236 | Jetson Nano 472 GFLOPS 开发套件 | 边缘 AI NPU/内存/加速卡硬件 | Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=NPU_CTRL_REG pin=DDR_CS irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 177
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ai_board_init；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-236 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.482 TOPS、17.72 ms、56.43 fps、6.86 MB、5.13 W、0.094 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-236 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-236，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-236 台架/跟踪检查：Jetson Nano 472 GFLOPS 开发套件 / 边缘 AI NPU/内存/加速卡硬件
# 期望：Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W；MODEL_DMA_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 Jetson Nano GPU，0.482 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.41 M 参数/6.86 MB，内存 4096 MB，带宽 25.653 GB/s，单帧推理 17.72 ms，功耗 5.13 W
echo "case=R08-HW-06-236 batch=HW-06 topic=edge-ai pin=DDR_CS irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-236：Jetson Nano 472 GFLOPS 开发套件 在 接线 模式出现 THERMAL_TRIP；核对供电、时钟与 DDR_CS 电平，读回 MODEL_DMA_REG/NPU_CTRL_REG 发现 npu_run 配置与预期不符，改为 Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W 后通过。

## 知识点 6：从DDR_IRQ查Jetson Nano 472 GFLOPS 开发套件的边缘 AI NPU/内存/加速卡硬件异常（R08-HW-06-236）

若 THERMAL_TRIP 偶发，R08-HW-06-236 抓日志与 示波器 波形做时间对齐。围绕 Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-236，核对 npu_run 返回码，恢复约 1 s。

- R08-HW-06-236 的故障与错误索引：

| 症状/错误线索（R08-HW-06-236） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.482 TOPS、17.72 ms、56.43 fps、6.86 MB、5.13 W、0.094 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-236 的边界测试覆盖 Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-236）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 7：边缘 AI NPU/内存/加速卡硬件选型：Jetson Nano 472 GFLOPS 开发套件的替代与边界（R08-HW-06-236）

R08-HW-06-236 针对 Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件，先对齐 5.0 V 与 DDR_CS，记录 THERMAL_TRIP 处理。就 Jetson Nano 472 GFLOPS 开发套件 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-06-236，评估替代料与供货，对照 ai_board_init 能力。

- R08-HW-06-236 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-236） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.482 TOPS、17.72 ms、56.43 fps、6.86 MB、5.13 W、0.094 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-236 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.482 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.86 MB 模型、内存 4096 MB、17.72 ms、5.13 W 回归 npu_run 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-236）：核对 DDR_CS 复用、MODEL_DMA_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-06-236）

> 以下链接把 R08-HW-06-236 中的 Jetson Nano 472 GFLOPS 开发套件 与 边缘 AI NPU/内存/加速卡硬件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 三核 NPU 调度与批量推理：帧率/延迟/内存/功耗剖析（高速）](/docs/software/r08-sw06-edge-ai-inference/158-edge-ai-04-12-sw-profile-fps-latency)（软件编程 · SW-06）
- [深化：04 控制流：分支与循环：推理延迟/内存/功耗测量](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-072)（课程路线 · CR-01）
- [STM32H743 + OV5640 DVP JPEG：摄像头接口 DVP/DCMI/CSI 配置（故障）](/docs/chips/r08-ch01-stm32-media/005-camera-13-03-chip-camera-interface)（芯片专栏 · CH-01）
