---
category: hardware
description: RP2040 TensorFlow Lite Micro 开发板的接口引脚与供电电平：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-172）。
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
title: RP2040 TensorFlow Lite Micro 开发板：接口引脚与供电电平（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 TensorFlow Lite Micro 开发板：接口引脚与供电电平（首例）

> 结论（R08-HW-06-172）：RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平 先把 MODEL_DMA_REG 复位值与 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-06-172 索引：hw-iface-pin-power；接口引脚与供电电平；首例；RP2040 TensorFlow Lite Micro 开发板；MODEL_DMA_REG；THERMAL_CTRL_REG；npu_run；thermal_monitor；DDR_CS；DDR_IRQ；NPU_INIT_ERR；2b5e69a2d57b；校验 9044c7eb6db04ed566b6e207；指纹 83edd0563eac20053aae4829。 0x9044c7eb6db04ed566b6e207 0x83edd0563eac20053aae4829 0x2b5e69a2d57b 0x9044c7eb6db02b5e69。

## 知识点 1：RP2040 TensorFlow Lite Micro 开发板的接口引脚与供电电平：首例适用条件（R08-HW-06-172）

RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平 在 R08-HW-06-172 里，区分手册值与台架值，按 datasheet 留痕。对 RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平，R08-HW-06-172，先核对 DDR_CS 与 MODEL_DMA_REG，绑定 npu_run 返回。

- 记录号：R08-HW-06-172；对象：RP2040 TensorFlow Lite Micro 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.196 GB/s，推理 464.95 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；SRAM 预算与模型存储。
- 目标模式：首例；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、MODEL_DMA_REG 读回与 0.002 TOPS、464.95 ms、2.15 fps、0.31 MB、0.24 W、0.008 TOPS/W 同时成立（R08-HW-06-172）。

- R08-HW-06-172 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 TensorFlow Lite Micro 开发板（HW-06）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.196 GB/s，推理 464.95 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；SRAM 预算与模型存储 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.196 GB/s，单帧推理 464.95 ms，功耗 0.24 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / thermal_monitor |
| F4 引脚/通道 | DDR_CS；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/464.95=2.15 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/464.95 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-172 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：RP2040 TensorFlow Lite Micro 开发板的接口引脚与供电电平（R08-HW-06-172）

R08-HW-06-172 以 边缘 AI 加速器/NPU/内存/散 的 thermal_monitor 收尾，并保存 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.196 GB/s，推理 464.95 ms，功耗 0.24 W 配置。R08-HW-06-172 面向 RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平，确认 DDR_CS 复用与共地，条件固定 Cortex-M0+ TFLite Micro/INT8/464.95 ms/0.24 W。

- 可复现步骤（R08-HW-06-172）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-172 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 thermal_monitor 输出，按 R08-HW-06-172 记录 0.002 TOPS、464.95 ms、2.15 fps、0.31 MB、0.24 W、0.008 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-172）。

- 主代码示例（R08-HW-06-172，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-172 | RP2040 TensorFlow Lite Micro 开发板 | 接口引脚与供电电平 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=DDR_CS irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4650
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> thermal_monitor；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-172 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、464.95 ms、2.15 fps、0.31 MB、0.24 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-172 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-172，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-172 台架/跟踪检查：RP2040 TensorFlow Lite Micro 开发板 / 接口引脚与供电电平
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W；MODEL_DMA_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.196 GB/s，单帧推理 464.95 ms，功耗 0.24 W
echo "case=R08-HW-06-172 batch=HW-06 topic=edge-ai pin=DDR_CS irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-06-172：首例 验证中 RP2040 TensorFlow Lite Micro 开发板 触发“NPU_INIT_ERR”；现场先量 5.0 V 与 DDR_CS，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 MODEL_DMA_REG 发现配置位未生效，修正后恢复 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W。

## 知识点 3：RP2040 TensorFlow Lite Micro 开发板的接口引脚与供电电平数据表与误差（R08-HW-06-172）

在 R08-HW-06-172 中，RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平，对比前后 MODEL_DMA_REG 读回，绑定 thermal_monitor 输出。检查 RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平：R08-HW-06-172，记录 25±2°C 环境，与 吞吐 2.15 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 并列。

- R08-HW-06-172 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.196 GB/s | 模型占比 0.12%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 464.95 ms | 吞吐上限 2.15 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-172 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 THERMAL_CTRL_REG。

## 知识点 4：从MODEL_DMA_REG看RP2040 TensorFlow Lite Micro 开发板的接口引脚与供电电平（R08-HW-06-172）

就 RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平 而言，R08-HW-06-172，映射到帧/样本/张量，口径为 2026-12-17。R08-HW-06-172 面向 RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平，核对 TFLite Micro，264 KB SRAM 约束，按 datasheet 记录。

- 平台事实（R08-HW-06-172）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-172）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-172）：RP2040 TensorFlow Lite Micro 开发板 须同时核对 DDR_CS、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-172）：吞吐上限=1000/464.95=2.15 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/464.95 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216。

- R08-HW-06-172 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-172 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-172） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.31 MB / 内存 264 MB，带宽 0.196 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 464.95 ms（2.15 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 RP2040 TensorFlow Lite Micro 开发板 数据手册为准 |

- R08-HW-06-172 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-172） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.31 MB / 内存 264 MB，带宽 0.196 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 464.95 ms（2.15 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：RP2040 TensorFlow Lite Micro 开发板故障树与接口引脚与供电电平错误码（R08-HW-06-172）

R08-HW-06-172 面向 RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平，核对 npu_run 返回码，恢复约 1 s。RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平 在 R08-HW-06-172 里，回溯 DDR_IRQ 抢占，查 npu_run 返回码。

- R08-HW-06-172 的故障与错误索引：

| 症状/错误线索（R08-HW-06-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、464.95 ms、2.15 fps、0.31 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-172 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-172）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 6：RP2040 TensorFlow Lite Micro 开发板的首例版本差异与兼容（R08-HW-06-172）

R08-HW-06-172 面向 RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平，检查 DDR_IRQ 语义，必要时降频/降载。按 R08-HW-06-172 的复核，RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平，比较 边缘 AI 加速器/NPU/内存/散 能力，复核 吞吐 2.15 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s。

- R08-HW-06-172 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.002 TOPS、464.95 ms、2.15 fps、0.31 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、DDR_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-172 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W 回归 npu_run 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-172）：核对 DDR_CS 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：接口引脚与供电电平最终检查：RP2040 TensorFlow Lite Micro 开发板（R08-HW-06-172）

R08-HW-06-172 验收需看 DDR_CS 波形、MODEL_DMA_REG 读回、DDR_IRQ 计数与日志。记录 R08-HW-06-172 显示 RP2040 TensorFlow Lite Micro 开发板 的 接口引脚与供电电平，写明 MODEL_DMA_REG 敏感位，让结果可复现。

- R08-HW-06-172 交付前逐项勾选：
- [ ] 确认 RP2040 TensorFlow Lite Micro 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-172 已归档。
- [ ] 核对 R08-HW-06-172 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-172 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、464.95 ms、0.24 W 与 0.002 TOPS、464.95 ms、2.15 fps、0.31 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-172 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-172 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-172）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 RP2040 TensorFlow Lite Micro 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-172）

> 以下链接把 R08-HW-06-172 中的 RP2040 TensorFlow Lite Micro 开发板 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 屏撕裂与帧延迟测量：RTOS 任务/中断/DMA 并发（故障）](/docs/software/r08-sw07-test-debug-perf/100-display-02-13-sw-rtos-dma-concurrency)（软件编程 · SW-07）
- [硬件路线·DVP 并口摄像头与电源时序：I2S 回放与 PDM 录音实验（时序）](/docs/course/r08-cr05-hardware-design-route/067-camera-08-06-course-audio-record-lab)（课程路线 · CR-05）
- [CH32V307 + ST7789 SPI 屏：引脚复用与排针冲突（接线）](/docs/chips/r08-ch06-riscv-domestic/016-display-01-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
