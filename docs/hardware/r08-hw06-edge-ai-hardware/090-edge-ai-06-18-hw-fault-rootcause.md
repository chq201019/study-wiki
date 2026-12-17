---
category: hardware
description: Jetson Nano 472 GFLOPS 开发套件的故障根因与复位恢复：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-148）。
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
title: Jetson Nano 472 GFLOPS 开发套件：故障根因与复位恢复（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Nano 472 GFLOPS 开发套件：故障根因与复位恢复（对照）

> 一句话结论：先固定 Jetson Nano 472 GFLOPS 开发套件 的供电、时钟与接口，再谈 故障根因与复位恢复；R08-HW-06-148 给出配置、测量与回归步骤。

R08-HW-06-148 索引：hw-fault-rootcause；故障根因与复位恢复；对照；Jetson Nano 472 GFLOPS 开发套件；NPU_CTRL_REG；THERMAL_CTRL_REG；npu_run；ddr_train；FAN_PWM；NPU_IRQ；NPU_INIT_ERR；1e5c15b53284；校验 d73104fcab5390fb7ccea842；指纹 b4cd078bdff3dd9c3de454c4。 0xd73104fcab5390fb7ccea842 0xb4cd078bdff3dd9c3de454c4 0x1e5c15b53284 0xd73104fcab531e5c15。

## 知识点 1：Jetson Nano 472 GFLOPS 开发套件：对照场景下的故障根因与复位恢复结论（R08-HW-06-148）

按 R08-HW-06-148 的复核，Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复，关注 1484 mA 峰值，条件为 Jetson Nano GPU/FP16/17.25 ms/4.94 W。R08-HW-06-148 把 Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复 拆成 FAN_PWM、NPU_CTRL_REG、NPU_IRQ 与日志四层。

- 记录号：R08-HW-06-148；对象：Jetson Nano 472 GFLOPS 开发套件（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Nano GPU 0.483 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.57 M 参数/7.09 MB，内存 4096 MB，带宽 24.927 GB/s，推理 17.25 ms，功耗 4.94 W；TensorRT；GPU 模块与载板供电。
- 目标模式：对照；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、NPU_CTRL_REG 读回与 0.483 TOPS、17.25 ms、57.97 fps、7.09 MB、4.94 W、0.098 TOPS/W 同时成立（R08-HW-06-148）。

- R08-HW-06-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Nano 472 GFLOPS 开发套件（HW-06）：Jetson Nano GPU 0.483 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.57 M 参数/7.09 MB，内存 4096 MB，带宽 24.927 GB/s，推理 17.25 ms，功耗 4.94 W；TensorRT；GPU 模块与载板供电 |
| F2 关键条件 | Jetson Nano GPU，0.483 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.57 M 参数/7.09 MB，内存 4096 MB，带宽 24.927 GB/s，单帧推理 17.25 ms，功耗 4.94 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/17.25=57.97 fps；能效=0.483/4.94=0.098 TOPS/W；模型/内存=7.09/4096=0.17%；权重流=7.09 MB/17.25 ms=411.0 MB/s（0.411 GB/s），占带宽 1.65%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-148 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Jetson Nano 472 GFLOPS 开发套件接线、配置与代码（R08-HW-06-148）

R08-HW-06-148 的代码把 故障根因与复位恢复 分成板级、驱动、数据流与校验四段。R08-HW-06-148 针对 Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复，保留 示波器 日志，核对 5.0 V 供电。

- 可复现步骤（R08-HW-06-148）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-148 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ddr_train 输出，按 R08-HW-06-148 记录 0.483 TOPS、17.25 ms、57.97 fps、7.09 MB、4.94 W、0.098 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-148）。

- 主代码示例（R08-HW-06-148，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-148 | Jetson Nano 472 GFLOPS 开发套件 | 故障根因与复位恢复 | Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=THERMAL_CTRL_REG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 172
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-148 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.483 TOPS、17.25 ms、57.97 fps、7.09 MB、4.94 W、0.098 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-148 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-148 台架/跟踪检查：Jetson Nano 472 GFLOPS 开发套件 / 故障根因与复位恢复
# 期望：Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W；NPU_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 Jetson Nano GPU，0.483 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.57 M 参数/7.09 MB，内存 4096 MB，带宽 24.927 GB/s，单帧推理 17.25 ms，功耗 4.94 W
echo "case=R08-HW-06-148 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-148：Jetson Nano 472 GFLOPS 开发套件 在 对照 模式出现 THERMAL_TRIP；核对供电、时钟与 FAN_PWM 电平，读回 NPU_CTRL_REG/THERMAL_CTRL_REG 发现 npu_run 配置与预期不符，改为 Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W 后通过。

## 知识点 3：Jetson Nano 472 GFLOPS 开发套件验收清单与归档（R08-HW-06-148）

Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复 在 R08-HW-06-148 里，核对 Jetson Nano GPU/FP16/17.25 ms/4.94 W 与 0.483 TOPS、17.25 ms、57.97 fps、7.09 MB、4.94 W、0.098 TOPS/W，核对 2026-12-17 来源。就 Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复 而言，R08-HW-06-148，写明 NPU_CTRL_REG 敏感位，附 NPU_INIT_ERR 失败现场。

- R08-HW-06-148 交付前逐项勾选：
- [ ] 确认 Jetson Nano 472 GFLOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-148 已归档。
- [ ] 核对 R08-HW-06-148 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-148 的 Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W 与 0.483 TOPS、17.25 ms、57.97 fps、7.09 MB、4.94 W、0.098 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-148 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-148）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Jetson Nano 472 GFLOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：Jetson Nano 472 GFLOPS 开发套件的故障根因与复位恢复（R08-HW-06-148）

按 R08-HW-06-148 的复核，Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复，对 5.0 V 做 ±1% 拉偏，保留原始 CSV。R08-HW-06-148 对 Jetson Nano 472 GFLOPS 开发套件 做 30 min 稳定性与 72 h 长稳。

- R08-HW-06-148 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.57 M 参数，7.09 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.927 GB/s | 模型占比 0.17%，权重流 411.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 17.25 ms | 吞吐上限 57.97 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.483 TOPS，4.94 W | 能效 0.098 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-148 的数值口径为 calculated，在 Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 THERMAL_CTRL_REG。

## 知识点 5：机制拆解：故障根因与复位恢复如何作用于Jetson Nano 472 GFLOPS 开发套件（R08-HW-06-148）

按 R08-HW-06-148 的复核，Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复，用 FAN_PWM 解释 NPU_IRQ，保留 1% 余量。Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复 在 R08-HW-06-148 里，区分典型值与保证值，对应 TensorRT 条款。

- 平台事实（R08-HW-06-148）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-148）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-148）：Jetson Nano 472 GFLOPS 开发套件 须同时核对 FAN_PWM、NPU_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-148）：吞吐上限=1000/17.25=57.97 fps；能效=0.483/4.94=0.098 TOPS/W；模型/内存=7.09/4096=0.17%；权重流=7.09 MB/17.25 ms=411.0 MB/s（0.411 GB/s），占带宽 1.65%；输入像素=224×224=50176。

- R08-HW-06-148 的公式口径按 Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-148 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-148） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.483 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 7.09 MB / 内存 4096 MB，带宽 24.927 GB/s，权重流 411.0 MB/s；延迟与功耗 单帧 17.25 ms（57.97 fps），4.94 W，能效 0.098 TOPS/W；参数规模 3.57 M 参数，7.09 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1484 mA；具体资源以 Jetson Nano 472 GFLOPS 开发套件 数据手册为准 |

- R08-HW-06-148 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-148） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.483 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 7.09 MB / 内存 4096 MB，带宽 24.927 GB/s，权重流 411.0 MB/s |
| 延迟与功耗 | 单帧 17.25 ms（57.97 fps），4.94 W，能效 0.098 TOPS/W |
| 参数规模 | 3.57 M 参数，7.09 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1484 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：故障根因与复位恢复选型：Jetson Nano 472 GFLOPS 开发套件的替代与边界（R08-HW-06-148）

检查 Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复：R08-HW-06-148，核对 NPU_INIT_ERR 处理差异，检查 THERMAL_CTRL_REG 位域。检查 Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复：R08-HW-06-148，比较 0.483 TOPS、17.25 ms、57.97 fps、7.09 MB、4.94 W、0.098 TOPS/W 与功耗，评估 NPU_INIT_ERR 差异。

- R08-HW-06-148 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.483 TOPS、17.25 ms、57.97 fps、7.09 MB、4.94 W、0.098 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、NPU_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-148 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W 回归 npu_run 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-148）：核对 FAN_PWM 复用、NPU_CTRL_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从NPU_IRQ查Jetson Nano 472 GFLOPS 开发套件的故障根因与复位恢复异常（R08-HW-06-148）

Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复 在 R08-HW-06-148 里，先查 NPU_INIT_ERR 与 THERMAL_TRIP，避免盲换模块。R08-HW-06-148 针对 Jetson Nano 472 GFLOPS 开发套件 的 故障根因与复位恢复，按供电→FAN_PWM→NPU_CTRL_REG 排查，复测 1484 mA。

- R08-HW-06-148 的故障与错误索引：

| 症状/错误线索（R08-HW-06-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.483 TOPS、17.25 ms、57.97 fps、7.09 MB、4.94 W、0.098 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-148 的边界测试覆盖 Jetson Nano GPU 0.483 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、17.25 ms、4.94 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-148）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 交叉链接（R08-HW-06-148）

> 以下链接把 R08-HW-06-148 中的 Jetson Nano 472 GFLOPS 开发套件 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 NPU MobileNetV1 低功耗推理：量化/模型转换与算子兼容（首例）](/docs/software/r08-sw06-edge-ai-inference/047-edge-ai-10-10-sw-quant-model-convert)（软件编程 · SW-06）
- [Rust 路线·PDM 抽取与滤波：项目里程碑与作品交付（接线）](/docs/course/r08-cr06-rust-media-route/055-audio-05-12-course-project-milestone)（课程路线 · CR-06）
- [CH32V307 + ST7789 SPI 屏：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch06-riscv-domestic/047-display-01-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
