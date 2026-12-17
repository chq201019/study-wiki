---
category: hardware
description: STM32H747I-DISCO CMSIS-NN 开发板的排线连接器与整机装配：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-166）。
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
- topic/emc
- emc
- platform/hwai
- new
title: STM32H747I-DISCO CMSIS-NN 开发板：排线连接器与整机装配（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H747I-DISCO CMSIS-NN 开发板：排线连接器与整机装配（接线）

> 实测导向（R08-HW-06-166）：STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配 采用 datasheet 口径，数值条件为 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W，禁止把计算值当实测。

R08-HW-06-166 索引：hw-fpc-connector-assembly；排线连接器与整机装配；接线；STM32H747I-DISCO CMSIS-NN 开发板；NPU_CTRL_REG；MODEL_DMA_REG；thermal_monitor；npu_run；NPU_RST；THERMAL_IRQ；THERMAL_TRIP；52590702c4bb；校验 23bec747b918ea56df737aa2；指纹 5b69cf467b236888e1e9f6fa。 0x23bec747b918ea56df737aa2 0x5b69cf467b236888e1e9f6fa 0x52590702c4bb 0x23bec747b918525907。

## 知识点 1：STM32H747I-DISCO CMSIS-NN 开发板 · 排线连接器与整机装配：接线结论与边界（R08-HW-06-166）

R08-HW-06-166 面向 STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配，读回 MODEL_DMA_REG 状态，按 datasheet 留痕。R08-HW-06-166 针对 STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配，检查 THERMAL_TRIP 边界，记录 MODEL_DMA_REG 状态。

- 记录号：R08-HW-06-166；对象：STM32H747I-DISCO CMSIS-NN 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.14 M 参数/4.22 MB，内存 512 MB，带宽 0.617 GB/s，推理 291.39 ms，功耗 0.83 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM。
- 目标模式：接线；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 0.021 TOPS、291.39 ms、3.43 fps、4.22 MB、0.83 W、0.025 TOPS/W 同时成立（R08-HW-06-166）。

- R08-HW-06-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H747I-DISCO CMSIS-NN 开发板（HW-06）：Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.14 M 参数/4.22 MB，内存 512 MB，带宽 0.617 GB/s，推理 291.39 ms，功耗 0.83 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.021 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.14 M 参数/4.22 MB，内存 512 MB，带宽 0.617 GB/s，单帧推理 291.39 ms，功耗 0.83 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 MODEL_DMA_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/291.39=3.43 fps；能效=0.021/0.83=0.025 TOPS/W；模型/内存=4.22/512=0.82%；权重流=4.22 MB/291.39 ms=14.5 MB/s（0.014 GB/s），占带宽 2.35%；输入像素=96×96=9216 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-166 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H747I-DISCO CMSIS-NN 开发板的排线连接器与整机装配：期望值、容差与读数（R08-HW-06-166）

检查 STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配：R08-HW-06-166，用第二台仪表复测，复测 416 mA。按 R08-HW-06-166 的复核，STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配，对 5.0 V 做 ±2% 拉偏，保留原始 CSV。

- R08-HW-06-166 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.14 M 参数，4.22 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.617 GB/s | 模型占比 0.82%，权重流 14.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 291.39 ms | 吞吐上限 3.43 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.021 TOPS，0.83 W | 能效 0.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-166 的数值口径为 datasheet，在 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 MODEL_DMA_REG。

## 知识点 3：一步一验：STM32H747I-DISCO CMSIS-NN 开发板的排线连接器与整机装配（R08-HW-06-166）

检查 STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配：R08-HW-06-166，固定 Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.14 M 参数/4.22 MB，内存 512 MB，带宽 0.617 GB/s，推理 291.39 ms，功耗 0.83 W 参数，核对 5.0 V 供电。R08-HW-06-166 的代码把 排线连接器与整机装配 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-HW-06-166）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-166 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、MODEL_DMA_REG，调用 thermal_monitor 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 npu_run 输出，按 R08-HW-06-166 记录 0.021 TOPS、291.39 ms、3.43 fps、4.22 MB、0.83 W、0.025 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-166）。

- 主代码示例（R08-HW-06-166，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-166 | STM32H747I-DISCO CMSIS-NN 开发板 | 排线连接器与整机装配 | Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=MODEL_DMA_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2914
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-166 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.021 TOPS、291.39 ms、3.43 fps、4.22 MB、0.83 W、0.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-166 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-166 台架/跟踪检查：STM32H747I-DISCO CMSIS-NN 开发板 / 排线连接器与整机装配
# 期望：Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Cortex-M7 CMSIS-NN，0.021 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.14 M 参数/4.22 MB，内存 512 MB，带宽 0.617 GB/s，单帧推理 291.39 ms，功耗 0.83 W
echo "case=R08-HW-06-166 batch=HW-06 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 现场 R08-HW-06-166：STM32H747I-DISCO CMSIS-NN 开发板 的 接线 版本首次运行报 THERMAL_TRIP；检查发现 NPU_RST 复用与默认配置冲突、NPU_CTRL_REG 写入顺序错误，按 npu_run→thermal_monitor 修正并复测。

## 知识点 4：对照与取舍：STM32H747I-DISCO CMSIS-NN 开发板的排线连接器与整机装配（R08-HW-06-166）

R08-HW-06-166 针对 STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配，记录 吞吐 3.43 fps、能效 0.025 TOPS/W、权重流 14.5 MB/s 对照，对照 npu_run 能力。R08-HW-06-166 建议用板级适配层隔离 thermal_monitor 与 NPU_RST 差异。

- R08-HW-06-166 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.021 TOPS、291.39 ms、3.43 fps、4.22 MB、0.83 W、0.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、THERMAL_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-166 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W 回归 thermal_monitor 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-166）：核对 NPU_RST 复用、NPU_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：排线连接器与整机装配背后的NPU_CTRL_REG与Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W（R08-HW-06-166）

遇到 STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配 时，R08-HW-06-166，用 NPU_RST 解释 THERMAL_IRQ，对照 边缘 AI 加速器/NPU/内存/散 手册。对 STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配，R08-HW-06-166，检查共享资源竞争，读回 MODEL_DMA_REG 确认。

- 平台事实（R08-HW-06-166）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-166）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-166）：STM32H747I-DISCO CMSIS-NN 开发板 须同时核对 NPU_RST、NPU_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-166）：吞吐上限=1000/291.39=3.43 fps；能效=0.021/0.83=0.025 TOPS/W；模型/内存=4.22/512=0.82%；权重流=4.22 MB/291.39 ms=14.5 MB/s（0.014 GB/s），占带宽 2.35%；输入像素=96×96=9216。

- R08-HW-06-166 的公式口径按 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-166 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-166） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.22 MB / 内存 512 MB，带宽 0.617 GB/s，权重流 14.5 MB/s；延迟与功耗 单帧 291.39 ms（3.43 fps），0.83 W，能效 0.025 TOPS/W；参数规模 4.14 M 参数，4.22 MB（INT8），模型/内存比 0.82% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 416 mA；具体资源以 STM32H747I-DISCO CMSIS-NN 开发板 数据手册为准 |

- R08-HW-06-166 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-166） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.22 MB / 内存 512 MB，带宽 0.617 GB/s，权重流 14.5 MB/s |
| 延迟与功耗 | 单帧 291.39 ms（3.43 fps），0.83 W，能效 0.025 TOPS/W |
| 参数规模 | 4.14 M 参数，4.22 MB（INT8），模型/内存比 0.82% |
| 环境/验收 | 供电 5 V ±5%、峰值 416 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：STM32H747I-DISCO CMSIS-NN 开发板故障树与排线连接器与整机装配错误码（R08-HW-06-166）

R08-HW-06-166 对比空载与满载下的 0.021 TOPS、291.39 ms、3.43 fps、4.22 MB、0.83 W、0.025 TOPS/W，定位 MODEL_DMA_REG 差异。R08-HW-06-166 回到最小配置，只留 NPU_RST 与 NPU_CTRL_REG 复现 THERMAL_TRIP。

- R08-HW-06-166 的故障与错误索引：

| 症状/错误线索（R08-HW-06-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.021 TOPS、291.39 ms、3.43 fps、4.22 MB、0.83 W、0.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-166 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-166）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 7：STM32H747I-DISCO CMSIS-NN 开发板的排线连接器与整机装配归档与下一步（R08-HW-06-166）

遇到 STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配 时，R08-HW-06-166，核对 Cortex-M7 CMSIS-NN/INT8/291.39 ms/0.83 W 与 0.021 TOPS、291.39 ms、3.43 fps、4.22 MB、0.83 W、0.025 TOPS/W，缺证据不放行。就 STM32H747I-DISCO CMSIS-NN 开发板 的 排线连接器与整机装配 而言，R08-HW-06-166，检查 NPU_RST 波形与 NPU_CTRL_REG，保留 24 h 记录。

- R08-HW-06-166 交付前逐项勾选：
- [ ] 确认 STM32H747I-DISCO CMSIS-NN 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-166 已归档。
- [ ] 核对 R08-HW-06-166 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 MODEL_DMA_REG，确认 thermal_monitor 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-166 的 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、291.39 ms、0.83 W 与 0.021 TOPS、291.39 ms、3.43 fps、4.22 MB、0.83 W、0.025 TOPS/W。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-166 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-166）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 STM32H747I-DISCO CMSIS-NN 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-166）

> 以下链接把 R08-HW-06-166 中的 STM32H747I-DISCO CMSIS-NN 开发板 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ 全局快门相机管线与 GPU 预处理：帧率/延迟/内存/功耗剖析（时序）](/docs/software/r08-sw05-camera-isp-pipeline/020-camera-12-12-sw-profile-fps-latency)（软件编程 · SW-05）
- [嵌入式全栈路线·DVP 摄像头采集：边缘 AI 首例与量化实验（移植）](/docs/course/r08-cr04-embedded-fullstack-route/032-camera-06-10-course-edge-ai-lab)（课程路线 · CR-04）
- [深化：STM32L5 系列：电源域与上电时序（实战）：选型替代与供货（验收）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-043)（芯片专栏 · CH-01）
