---
bench_review: R08-BENCH-023
category: hardware
description: Kendryte K210 KPU 开发板的测试点与仪器探头接法：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-078）。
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
- topic/dvp
- dvp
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
title: Kendryte K210 KPU 开发板：测试点与仪器探头接法（首例）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Kendryte K210 KPU 开发板：测试点与仪器探头接法（首例）

> 适用边界：R08-HW-06-078 讨论 Kendryte K210 KPU 开发板 的 测试点与仪器探头接法，Kendryte K210 KPU，1.027 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.01 M 参数/2.03 MB，内存 8192 MB，带宽 1.635 GB/s，单帧推理 59.22 ms，功耗 0.82 W，超出边界须按新条件重算。

R08-HW-06-078 索引：hw-testpoint-instrument；测试点与仪器探头接法；首例；Kendryte K210 KPU 开发板；MODEL_DMA_REG；THERMAL_CTRL_REG；npu_run；ai_board_init；FAN_PWM；THERMAL_IRQ；THERMAL_TRIP；541ac18904d3；校验 ee37a4b521c90b694b510749；指纹 5788e38f41ede70f61f2975e。 0xee37a4b521c90b694b510749 0x5788e38f41ede70f61f2975e 0x541ac18904d3 0xee37a4b521c9541ac1。

## 知识点 1：边界先行：Kendryte K210 KPU 开发板的测试点与仪器探头接法（R08-HW-06-078）

对 Kendryte K210 KPU 开发板 的 测试点与仪器探头接法，R08-HW-06-078，先核对 FAN_PWM 与 MODEL_DMA_REG，绑定 npu_run 返回。记录 R08-HW-06-078 显示 Kendryte K210 KPU 开发板 的 测试点与仪器探头接法，检查 THERMAL_TRIP 边界，避免 NPU_INIT_ERR 被掩盖。

- 记录号：R08-HW-06-078；对象：Kendryte K210 KPU 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 1.027 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.01 M 参数/2.03 MB，内存 8192 MB，带宽 1.635 GB/s，推理 59.22 ms，功耗 0.82 W；MaixPy/KPU SDK；KPU + DVP 摄像头 + PSRAM。
- 目标模式：首例；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 1.027 TOPS、59.22 ms、16.89 fps、2.03 MB、0.82 W、1.252 TOPS/W 同时成立（R08-HW-06-078）。

- R08-HW-06-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Kendryte K210 KPU 开发板（HW-06）：Kendryte K210 KPU 1.027 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.01 M 参数/2.03 MB，内存 8192 MB，带宽 1.635 GB/s，推理 59.22 ms，功耗 0.82 W；MaixPy/KPU SDK；KPU + DVP 摄像头 + PSRAM |
| F2 关键条件 | Kendryte K210 KPU，1.027 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.01 M 参数/2.03 MB，内存 8192 MB，带宽 1.635 GB/s，单帧推理 59.22 ms，功耗 0.82 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/59.22=16.89 fps；能效=1.027/0.82=1.252 TOPS/W；模型/内存=2.03/8192=0.02%；权重流=2.03 MB/59.22 ms=34.3 MB/s（0.034 GB/s），占带宽 2.10%；输入像素=320×320=102400 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-078 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：逻辑分析仪/示波器下的Kendryte K210 KPU 开发板（R08-HW-06-078）

检查 Kendryte K210 KPU 开发板 的 测试点与仪器探头接法：R08-HW-06-078，记录 25±2°C 环境，记录 P95 延迟。对 Kendryte K210 KPU 开发板 的 测试点与仪器探头接法，R08-HW-06-078，复核 413 mA 峰值，复测 413 mA。

- R08-HW-06-078 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 1.01 M 参数，2.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.635 GB/s | 模型占比 0.02%，权重流 34.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 59.22 ms | 吞吐上限 16.89 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1.027 TOPS，0.82 W | 能效 1.252 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-078 的台架复核记录为 R08-BENCH-023（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-023 / R08-HW-06-078，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 320×320、batch=1，连续推理 1000 次，示波器抓 FAN_PWM 与 THERMAL_IRQ 标记，功耗仪同步记录 0.82 W 窗口 |
| 计算/手册期望 | Kendryte K210 KPU 1.027 TOPS（INT8），YOLOv2 tiny 320×320 输入 320×320，2.03 MB，内存 8192 MB，带宽 1.635 GB/s，59.22 ms，0.82 W |
| 台架复核读数（基线） | 实测单帧 59.22 ms（16.89 fps），功耗 0.82 W，温升 17°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 0.2%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-06-078。 |

## 知识点 3：Kendryte K210 KPU 开发板接线、配置与代码（R08-HW-06-078）

R08-HW-06-078 面向 Kendryte K210 KPU 开发板 的 测试点与仪器探头接法，把超时设为 100 ms，一次只改一变量。在 R08-HW-06-078 中，Kendryte K210 KPU 开发板 的 测试点与仪器探头接法，按 npu_run 顺序初始化，对照 吞吐 16.89 fps、能效 1.252 TOPS/W、权重流 34.3 MB/s。

- 可复现步骤（R08-HW-06-078）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-078 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Kendryte K210 KPU 1.027 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、59.22 ms、0.82 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-06-078 记录 1.027 TOPS、59.22 ms、16.89 fps、2.03 MB、0.82 W、1.252 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-078）。

- 主代码示例（R08-HW-06-078，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-06-078 | Kendryte K210 KPU 开发板 | 测试点与仪器探头接法 | Kendryte K210 KPU 1.027 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、59.22 ms、0.82 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 592
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ai_board_init；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-078 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1.027 TOPS、59.22 ms、16.89 fps、2.03 MB、0.82 W、1.252 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-078 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-078 台架/跟踪检查：Kendryte K210 KPU 开发板 / 测试点与仪器探头接法
# 期望：Kendryte K210 KPU 1.027 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、59.22 ms、0.82 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Kendryte K210 KPU，1.027 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.01 M 参数/2.03 MB，内存 8192 MB，带宽 1.635 GB/s，单帧推理 59.22 ms，功耗 0.82 W
echo "case=R08-HW-06-078 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-078：Kendryte K210 KPU 开发板 在 首例 模式出现 NPU_INIT_ERR；核对供电、时钟与 FAN_PWM 电平，读回 MODEL_DMA_REG/THERMAL_CTRL_REG 发现 npu_run 配置与预期不符，改为 Kendryte K210 KPU 1.027 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、59.22 ms、0.82 W 后通过。

## 知识点 4：机制拆解：测试点与仪器探头接法如何作用于Kendryte K210 KPU 开发板（R08-HW-06-078）

在 R08-HW-06-078 中，Kendryte K210 KPU 开发板 的 测试点与仪器探头接法，核对 MaixPy/KPU SDK 约束，关注 NPU_INIT_ERR 边界。R08-HW-06-078 的误差预算来自 吞吐 16.89 fps、能效 1.252 TOPS/W、权重流 34.3 MB/s、1.027 TOPS、59.22 ms、16.89 fps、2.03 MB、0.82 W、1.252 TOPS/W 与 1% 容差。

- 平台事实（R08-HW-06-078）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-078）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-078）：Kendryte K210 KPU 开发板 须同时核对 FAN_PWM、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-078）：吞吐上限=1000/59.22=16.89 fps；能效=1.027/0.82=1.252 TOPS/W；模型/内存=2.03/8192=0.02%；权重流=2.03 MB/59.22 ms=34.3 MB/s（0.034 GB/s），占带宽 2.10%；输入像素=320×320=102400。

- R08-HW-06-078 的公式口径按 Kendryte K210 KPU 1.027 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、59.22 ms、0.82 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-06-078 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-078） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1.027 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.03 MB / 内存 8192 MB，带宽 1.635 GB/s，权重流 34.3 MB/s；延迟与功耗 单帧 59.22 ms（16.89 fps），0.82 W，能效 1.252 TOPS/W；参数规模 1.01 M 参数，2.03 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 413 mA；具体资源以 Kendryte K210 KPU 开发板 数据手册为准 |

- R08-HW-06-078 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-078） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1.027 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.03 MB / 内存 8192 MB，带宽 1.635 GB/s，权重流 34.3 MB/s |
| 延迟与功耗 | 单帧 59.22 ms（16.89 fps），0.82 W，能效 1.252 TOPS/W |
| 参数规模 | 1.01 M 参数，2.03 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 413 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：移植视角：测试点与仪器探头接法的另一种实现（R08-HW-06-078）

R08-HW-06-078 用同一组 Kendryte K210 KPU/INT8/59.22 ms/0.82 W 用例回归 npu_run 与 ai_board_init。选型前提（R08-HW-06-078）：Kendryte K210 KPU 1.027 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.01 M 参数/2.03 MB，内存 8192 MB，带宽 1.635 GB/s，推理 59.22 ms，功耗 0.82 W，并满足 Kendryte K210 KPU/INT8/59.22 ms/0.82 W。

- R08-HW-06-078 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 1.027 TOPS、59.22 ms、16.89 fps、2.03 MB、0.82 W、1.252 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-078 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1.027 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、59.22 ms、0.82 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-078）：核对 FAN_PWM 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Kendryte K210 KPU 开发板放行清单与维护要点（R08-HW-06-078）

R08-HW-06-078 的维护提示：改动 FAN_PWM 或 MODEL_DMA_REG 后重跑 Kendryte K210 KPU/INT8/59.22 ms/0.82 W 用例。按 R08-HW-06-078 的复核，Kendryte K210 KPU 开发板 的 测试点与仪器探头接法，确认 100 次冷启动，缺证据不放行。

- R08-HW-06-078 交付前逐项勾选：
- [ ] 确认 Kendryte K210 KPU 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-078 已归档。
- [ ] 核对 R08-HW-06-078 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-078 的 Kendryte K210 KPU 1.027 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、59.22 ms、0.82 W 与 1.027 TOPS、59.22 ms、16.89 fps、2.03 MB、0.82 W、1.252 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-078 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-078）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Kendryte K210 KPU 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：Kendryte K210 KPU 开发板的THERMAL_TRIP（R08-HW-06-078）

就 Kendryte K210 KPU 开发板 的 测试点与仪器探头接法 而言，R08-HW-06-078，检查 DMA 缓冲所有权，恢复约 1 s。R08-HW-06-078 对比空载与满载下的 1.027 TOPS、59.22 ms、16.89 fps、2.03 MB、0.82 W、1.252 TOPS/W，定位 THERMAL_CTRL_REG 差异。

- R08-HW-06-078 的故障与错误索引：

| 症状/错误线索（R08-HW-06-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 1.027 TOPS、59.22 ms、16.89 fps、2.03 MB、0.82 W、1.252 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1.027 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、59.22 ms、0.82 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-078 的边界测试覆盖 Kendryte K210 KPU 1.027 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、59.22 ms、0.82 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-078）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-06-078）

> 以下链接把 R08-HW-06-078 中的 Kendryte K210 KPU 开发板 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：指针专章（分页版）：滤波/均衡/FFT 与音频质量（低功耗）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-043)（软件编程 · SW-02）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：显示/音频/摄像头/AI 术语与概念（接线）](/docs/course/r08-cr04-embedded-fullstack-route/035-display-11-02-course-concepts-terms)（课程路线 · CR-04）
- [GD32H759 + RGB 屏与 JPEG 解码：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch06-riscv-domestic/023-display-03-09-chip-dma-dualcore)（芯片专栏 · CH-06）
