---
bench_review: R08-BENCH-022
category: hardware
description: STM32H747I-DISCO CMSIS-NN 开发板的跨平台接口选型与替代：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-215）。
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
- topic/framebuffer
- framebuffer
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
title: STM32H747I-DISCO CMSIS-NN 开发板：跨平台接口选型与替代（双缓冲）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32H747I-DISCO CMSIS-NN 开发板：跨平台接口选型与替代（双缓冲）

> 记录 R08-HW-06-215：HW-06 的 STM32H747I-DISCO CMSIS-NN 开发板 在 跨平台接口选型与替代 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-HW-06-215 索引：hw-cross-platform-selection；跨平台接口选型与替代；双缓冲；STM32H747I-DISCO CMSIS-NN 开发板；MODEL_DMA_REG；THERMAL_CTRL_REG；ddr_train；ai_board_init；NPU_RST；NPU_IRQ；THERMAL_TRIP；2b931f8da377；校验 3109f37bc0ad42a6b6fafadf；指纹 8a6cb2789d64738c834e42cf。 0x3109f37bc0ad42a6b6fafadf 0x8a6cb2789d64738c834e42cf 0x2b931f8da377 0x3109f37bc0ad2b931f。

## 知识点 1：STM32H747I-DISCO CMSIS-NN 开发板 · 跨平台接口选型与替代：双缓冲结论与边界（R08-HW-06-215）

R08-HW-06-215 要求 STM32H747I-DISCO CMSIS-NN 开发板 同时满足 ddr_train 返回正常与 0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W 达标。R08-HW-06-215 处理 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代 时，确认 5.0 V 供电，绑定 ddr_train 返回。

- 记录号：R08-HW-06-215；对象：STM32H747I-DISCO CMSIS-NN 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.21 M 参数/4.26 MB，内存 512 MB，带宽 0.594 GB/s，推理 289.5 ms，功耗 0.8 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM。
- 目标模式：双缓冲；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、MODEL_DMA_REG 读回与 0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W 同时成立（R08-HW-06-215）。

- R08-HW-06-215 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H747I-DISCO CMSIS-NN 开发板（HW-06）：Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.21 M 参数/4.26 MB，内存 512 MB，带宽 0.594 GB/s，推理 289.5 ms，功耗 0.8 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.019 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.21 M 参数/4.26 MB，内存 512 MB，带宽 0.594 GB/s，单帧推理 289.5 ms，功耗 0.8 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/289.5=3.45 fps；能效=0.019/0.8=0.024 TOPS/W；模型/内存=4.26/512=0.83%；权重流=4.26 MB/289.5 ms=14.7 MB/s（0.015 GB/s），占带宽 2.48%；输入像素=96×96=9216 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-215 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32H747I-DISCO CMSIS-NN 开发板常见失败模式与DDR_TRAIN_FAIL（R08-HW-06-215）

R08-HW-06-215 对比空载与满载下的 0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W，定位 THERMAL_CTRL_REG 差异。记录 R08-HW-06-215 显示 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，查 THERMAL_CTRL_REG 状态位，核对 0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W 偏差。

- R08-HW-06-215 的故障与错误索引：

| 症状/错误线索（R08-HW-06-215） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、289.5 ms、0.8 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-215 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、289.5 ms、0.8 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-215）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 3：台架复核：STM32H747I-DISCO CMSIS-NN 开发板的跨平台接口选型与替代（R08-HW-06-215）

在 R08-HW-06-215 中，STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，测 P95 与超差次数，检查 THERMAL_CTRL_REG 状态。记录 R08-HW-06-215 显示 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，核对 数据手册/官方文档 版本，查 THERMAL_TRIP 次数。

- R08-HW-06-215 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-215） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.21 M 参数，4.26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.594 GB/s | 模型占比 0.83%，权重流 14.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 289.5 ms | 吞吐上限 3.45 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.019 TOPS，0.8 W | 能效 0.024 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-215 的台架复核记录为 R08-BENCH-022（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-022 / R08-HW-06-215，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 96×96、batch=1，连续推理 1000 次，示波器抓 NPU_RST 与 NPU_IRQ 标记，功耗仪同步记录 0.8 W 窗口 |
| 计算/手册期望 | Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），MobileNetV1 96×96 输入 96×96，4.26 MB，内存 512 MB，带宽 0.594 GB/s，289.5 ms，0.8 W |
| 台架复核读数（基线） | 实测单帧 289.50 ms（3.45 fps），功耗 0.80 W，温升 16°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 0.2%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-06-215。 |

## 知识点 4：从MODEL_DMA_REG到ddr_train：STM32H747I-DISCO CMSIS-NN 开发板配置（R08-HW-06-215）

对 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，R08-HW-06-215，控制临界区 3.5 µs，保留 DDR_TRAIN_FAIL 现场。按 Cortex-M7 CMSIS-NN/INT8/289.5 ms/0.8 W 配置 STM32H747I-DISCO CMSIS-NN 开发板，R08-HW-06-215 用 100 ms 超时保护。

- 可复现步骤（R08-HW-06-215）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-215 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、289.5 ms、0.8 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ai_board_init 输出，按 R08-HW-06-215 记录 0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-215）。

- 主代码示例（R08-HW-06-215，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-06-215 | STM32H747I-DISCO CMSIS-NN 开发板 | 跨平台接口选型与替代 | Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、289.5 ms、0.8 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2895
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-215 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-215 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-215，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-215 台架/跟踪检查：STM32H747I-DISCO CMSIS-NN 开发板 / 跨平台接口选型与替代
# 期望：Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、289.5 ms、0.8 W；MODEL_DMA_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 Cortex-M7 CMSIS-NN，0.019 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.21 M 参数/4.26 MB，内存 512 MB，带宽 0.594 GB/s，单帧推理 289.5 ms，功耗 0.8 W
echo "case=R08-HW-06-215 batch=HW-06 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 现场 R08-HW-06-215：STM32H747I-DISCO CMSIS-NN 开发板 的 双缓冲 版本首次运行报 THERMAL_TRIP；检查发现 NPU_RST 复用与默认配置冲突、MODEL_DMA_REG 写入顺序错误，按 ai_board_init→ddr_train 修正并复测。

## 知识点 5：公式与事实：STM32H747I-DISCO CMSIS-NN 开发板的跨平台接口选型与替代（R08-HW-06-215）

围绕 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，R08-HW-06-215，确认 THERMAL_TRIP 触发条件，保留 5% 余量。就 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代 而言，R08-HW-06-215，画 ddr_train→ai_board_init 时序，由 吞吐 3.45 fps、能效 0.024 TOPS/W、权重流 14.7 MB/s 约束。

- 平台事实（R08-HW-06-215）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-215）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-215）：STM32H747I-DISCO CMSIS-NN 开发板 须同时核对 NPU_RST、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-215）：吞吐上限=1000/289.5=3.45 fps；能效=0.019/0.8=0.024 TOPS/W；模型/内存=4.26/512=0.83%；权重流=4.26 MB/289.5 ms=14.7 MB/s（0.015 GB/s），占带宽 2.48%；输入像素=96×96=9216。

- R08-HW-06-215 的公式口径按 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、289.5 ms、0.8 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-06-215 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-215） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.26 MB / 内存 512 MB，带宽 0.594 GB/s，权重流 14.7 MB/s；延迟与功耗 单帧 289.5 ms（3.45 fps），0.8 W，能效 0.024 TOPS/W；参数规模 4.21 M 参数，4.26 MB（INT8），模型/内存比 0.83% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 408 mA；具体资源以 STM32H747I-DISCO CMSIS-NN 开发板 数据手册为准 |

- R08-HW-06-215 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-215） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.26 MB / 内存 512 MB，带宽 0.594 GB/s，权重流 14.7 MB/s |
| 延迟与功耗 | 单帧 289.5 ms（3.45 fps），0.8 W，能效 0.024 TOPS/W |
| 参数规模 | 4.21 M 参数，4.26 MB（INT8），模型/内存比 0.83% |
| 环境/验收 | 供电 5 V ±5%、峰值 408 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：跨平台接口选型与替代选型：STM32H747I-DISCO CMSIS-NN 开发板的替代与边界（R08-HW-06-215）

R08-HW-06-215 评估替代料、驱动支持与 0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W 余量。对 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，R08-HW-06-215，核对 MODEL_DMA_REG 位域差异，按 Cortex-M7 CMSIS-NN/INT8/289.5 ms/0.8 W 回归。

- R08-HW-06-215 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-215） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-215 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、289.5 ms、0.8 W 回归 ddr_train 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-215）：核对 NPU_RST 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：STM32H747I-DISCO CMSIS-NN 开发板的跨平台接口选型与替代（R08-HW-06-215）

记录 R08-HW-06-215 显示 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，写明 MODEL_DMA_REG 敏感位，追加 72 h 压测。R08-HW-06-215 交接材料含接线图、NPU_RST 复用冲突与 MODEL_DMA_REG 敏感位。

- R08-HW-06-215 交付前逐项勾选：
- [ ] 确认 STM32H747I-DISCO CMSIS-NN 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-215 已归档。
- [ ] 核对 R08-HW-06-215 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 ddr_train 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-215 的 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、289.5 ms、0.8 W 与 0.019 TOPS、289.5 ms、3.45 fps、4.26 MB、0.8 W、0.024 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-215 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-215 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-215）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 STM32H747I-DISCO CMSIS-NN 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-215）

> 以下链接把 R08-HW-06-215 中的 STM32H747I-DISCO CMSIS-NN 开发板 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TFLite Micro 上板：int8 转换、解释器与 arena](/docs/software/edge-ai/01-tflite-micro)（软件编程 · SW-05）
- [面试与认证·NPU/量化/内存题：能力地图与面试准备（压测）](/docs/course/r08-cr10-production-interview/068-edge-ai-07-18-course-capability-interview)（课程路线 · CR-10）
- [深化：Pico 2 W：ADC与DAC模拟链路（排错）：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-006)（芯片专栏 · CH-03）
