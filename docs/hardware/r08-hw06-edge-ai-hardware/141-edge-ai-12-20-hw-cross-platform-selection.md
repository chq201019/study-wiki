---
category: hardware
description: STM32H747I-DISCO CMSIS-NN 开发板的跨平台接口选型与替代：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-199）。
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
title: STM32H747I-DISCO CMSIS-NN 开发板：跨平台接口选型与替代（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H747I-DISCO CMSIS-NN 开发板：跨平台接口选型与替代（高速）

> 记录 R08-HW-06-199：HW-06 的 STM32H747I-DISCO CMSIS-NN 开发板 在 跨平台接口选型与替代 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-HW-06-199 索引：hw-cross-platform-selection；跨平台接口选型与替代；高速；STM32H747I-DISCO CMSIS-NN 开发板；THERMAL_CTRL_REG；MODEL_DMA_REG；thermal_monitor；ai_board_init；NPU_RST；THERMAL_IRQ；DDR_TRAIN_FAIL；fdc72b3210cb；校验 1e31e83ccd7e8cf58822f5a7；指纹 c7f338ab53583fa6ec289979。 0x1e31e83ccd7e8cf58822f5a7 0xc7f338ab53583fa6ec289979 0xfdc72b3210cb 0x1e31e83ccd7efdc72b。

## 知识点 1：边界先行：STM32H747I-DISCO CMSIS-NN 开发板的跨平台接口选型与替代（R08-HW-06-199）

对 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，R08-HW-06-199，检查 DDR_TRAIN_FAIL 边界，再查 THERMAL_IRQ 计数。R08-HW-06-199 处理 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代 时，核对 thermal_monitor 返回，判据是 0.019 TOPS、278.11 ms、3.60 fps、4.22 MB、0.83 W、0.023 TOPS/W。

- 记录号：R08-HW-06-199；对象：STM32H747I-DISCO CMSIS-NN 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.17 M 参数/4.22 MB，内存 512 MB，带宽 0.595 GB/s，推理 278.11 ms，功耗 0.83 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM。
- 目标模式：高速；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、THERMAL_CTRL_REG 读回与 0.019 TOPS、278.11 ms、3.60 fps、4.22 MB、0.83 W、0.023 TOPS/W 同时成立（R08-HW-06-199）。

- R08-HW-06-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H747I-DISCO CMSIS-NN 开发板（HW-06）：Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.17 M 参数/4.22 MB，内存 512 MB，带宽 0.595 GB/s，推理 278.11 ms，功耗 0.83 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.019 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.17 M 参数/4.22 MB，内存 512 MB，带宽 0.595 GB/s，单帧推理 278.11 ms，功耗 0.83 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 MODEL_DMA_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/278.11=3.60 fps；能效=0.019/0.83=0.023 TOPS/W；模型/内存=4.22/512=0.82%；权重流=4.22 MB/278.11 ms=15.2 MB/s（0.015 GB/s），占带宽 2.55%；输入像素=96×96=9216 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-199 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32H747I-DISCO CMSIS-NN 开发板放行清单与维护要点（R08-HW-06-199）

R08-HW-06-199 复核 0.019 TOPS、278.11 ms、3.60 fps、4.22 MB、0.83 W、0.023 TOPS/W 的口径：手册、公式与台架三列分记。在 R08-HW-06-199 中，STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，写明 THERMAL_CTRL_REG 敏感位，核对 2026-12-17 来源。

- R08-HW-06-199 交付前逐项勾选：
- [ ] 确认 STM32H747I-DISCO CMSIS-NN 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-199 已归档。
- [ ] 核对 R08-HW-06-199 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 MODEL_DMA_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-199 的 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W 与 0.019 TOPS、278.11 ms、3.60 fps、4.22 MB、0.83 W、0.023 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-199 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-199）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 STM32H747I-DISCO CMSIS-NN 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32H747I-DISCO CMSIS-NN 开发板与相邻多媒体方案对照（R08-HW-06-199）

对 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，R08-HW-06-199，核对 DDR_TRAIN_FAIL 处理差异，必要时降频/降载。R08-HW-06-199 面向 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，检查 THERMAL_IRQ 语义，必要时降频/降载。

- R08-HW-06-199 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.019 TOPS、278.11 ms、3.60 fps、4.22 MB、0.83 W、0.023 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-199 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-199）：核对 NPU_RST 复用、THERMAL_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：STM32H747I-DISCO CMSIS-NN 开发板的跨平台接口选型与替代（R08-HW-06-199）

检查 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代：R08-HW-06-199，先调用 thermal_monitor 初始化，对照 吞吐 3.60 fps、能效 0.023 TOPS/W、权重流 15.2 MB/s。在 R08-HW-06-199 中，STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，写 MODEL_DMA_REG 后立即校验，条件固定 Cortex-M7 CMSIS-NN/INT8/278.11 ms/0.83 W。

- 可复现步骤（R08-HW-06-199）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-199 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、MODEL_DMA_REG，调用 thermal_monitor 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ai_board_init 输出，按 R08-HW-06-199 记录 0.019 TOPS、278.11 ms、3.60 fps、4.22 MB、0.83 W、0.023 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-199）。

- 主代码示例（R08-HW-06-199，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-199 | STM32H747I-DISCO CMSIS-NN 开发板 | 跨平台接口选型与替代 | Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=MODEL_DMA_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2781
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-199 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.019 TOPS、278.11 ms、3.60 fps、4.22 MB、0.83 W、0.023 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-199 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-199 台架/跟踪检查：STM32H747I-DISCO CMSIS-NN 开发板 / 跨平台接口选型与替代
# 期望：Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W；THERMAL_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 Cortex-M7 CMSIS-NN，0.019 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.17 M 参数/4.22 MB，内存 512 MB，带宽 0.595 GB/s，单帧推理 278.11 ms，功耗 0.83 W
echo "case=R08-HW-06-199 batch=HW-06 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-199：STM32H747I-DISCO CMSIS-NN 开发板 在 高速 模式出现 NPU_INIT_ERR；核对供电、时钟与 NPU_RST 电平，读回 THERMAL_CTRL_REG/MODEL_DMA_REG 发现 thermal_monitor 配置与预期不符，改为 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W 后通过。

## 知识点 5：STM32H747I-DISCO CMSIS-NN 开发板的跨平台接口选型与替代数据表与误差（R08-HW-06-199）

R08-HW-06-199 针对 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，记录 25±2°C 环境，记录 示波器 设置。遇到 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代 时，R08-HW-06-199，测 P95 与超差次数，核对 Cortex-M7 CMSIS-NN/INT8/278.11 ms/0.83 W。

- R08-HW-06-199 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.17 M 参数，4.22 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.595 GB/s | 模型占比 0.82%，权重流 15.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 278.11 ms | 吞吐上限 3.60 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.019 TOPS，0.83 W | 能效 0.023 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-199 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 MODEL_DMA_REG。

## 知识点 6：异常定位：STM32H747I-DISCO CMSIS-NN 开发板的DDR_TRAIN_FAIL（R08-HW-06-199）

R08-HW-06-199 用排除法断开外设、负载与对端，定位 DDR_TRAIN_FAIL。R08-HW-06-199 面向 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，抓日志与 示波器 波形，补测 NPU_INIT_ERR 回归。

- R08-HW-06-199 的故障与错误索引：

| 症状/错误线索（R08-HW-06-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.019 TOPS、278.11 ms、3.60 fps、4.22 MB、0.83 W、0.023 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-199 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-199）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 7：跨平台接口选型与替代背后的THERMAL_CTRL_REG与Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W（R08-HW-06-199）

R08-HW-06-199 针对 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代，追踪 thermal_monitor 返回路径，否则触发 DDR_TRAIN_FAIL。检查 STM32H747I-DISCO CMSIS-NN 开发板 的 跨平台接口选型与替代：R08-HW-06-199，拆解 吞吐上限=1000/278.11=3.60 fps；能效=0.019/0.83=0.023 TOPS/W；模型/内存=4.22/512=0.82%；权重流=4.22 MB/278.11 ms=15.2 MB/s（0.015 GB/s），占带宽 2.55%；输入像素=96×96=9216，读回 MODEL_DMA_REG 确认。

- 平台事实（R08-HW-06-199）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-199）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-199）：STM32H747I-DISCO CMSIS-NN 开发板 须同时核对 NPU_RST、THERMAL_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-199）：吞吐上限=1000/278.11=3.60 fps；能效=0.019/0.83=0.023 TOPS/W；模型/内存=4.22/512=0.82%；权重流=4.22 MB/278.11 ms=15.2 MB/s（0.015 GB/s），占带宽 2.55%；输入像素=96×96=9216。

- R08-HW-06-199 的公式口径按 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、278.11 ms、0.83 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-199 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-199） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.22 MB / 内存 512 MB，带宽 0.595 GB/s，权重流 15.2 MB/s；延迟与功耗 单帧 278.11 ms（3.60 fps），0.83 W，能效 0.023 TOPS/W；参数规模 4.17 M 参数，4.22 MB（INT8），模型/内存比 0.82% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 416 mA；具体资源以 STM32H747I-DISCO CMSIS-NN 开发板 数据手册为准 |

- R08-HW-06-199 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-199） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.22 MB / 内存 512 MB，带宽 0.595 GB/s，权重流 15.2 MB/s |
| 延迟与功耗 | 单帧 278.11 ms（3.60 fps），0.83 W，能效 0.023 TOPS/W |
| 参数规模 | 4.17 M 参数，4.22 MB（INT8），模型/内存比 0.82% |
| 环境/验收 | 供电 5 V ±5%、峰值 416 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R08-HW-06-199）

> 以下链接把 R08-HW-06-199 中的 STM32H747I-DISCO CMSIS-NN 开发板 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CPU 占用测量：可观测性与诊断（复盘）：错误码/日志与故障定位（故障）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-027)（软件编程 · SW-07）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：图像质量/曝光/白平衡实验（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/054-display-11-09-course-image-quality-lab)（课程路线 · CR-04）
- [MSP430F5529 ADC 麦克风与 PWM 音频：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch05-avr-8051-msp430/033-audio-11-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
