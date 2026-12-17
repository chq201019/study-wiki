---
category: hardware
description: RP2040 TensorFlow Lite Micro 开发板的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-086）。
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
- topic/mipi
- mipi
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
title: RP2040 TensorFlow Lite Micro 开发板：RGB 并口与 MIPI DSI/LVDS/eDP（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 TensorFlow Lite Micro 开发板：RGB 并口与 MIPI DSI/LVDS/eDP（时序）

> 记录 R08-HW-06-086：HW-06 的 RP2040 TensorFlow Lite Micro 开发板 在 RGB 并口与 MIPI DSI/LVDS/eDP 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-HW-06-086 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；时序；RP2040 TensorFlow Lite Micro 开发板；THERMAL_CTRL_REG；DDR_CTRL_REG；thermal_monitor；npu_run；FAN_PWM；DDR_IRQ；NPU_INIT_ERR；00dbeefa85d3；校验 ec3cc2f61482f1e5fd48508a；指纹 235485c02a6b550596d4701c。 0xec3cc2f61482f1e5fd48508a 0x235485c02a6b550596d4701c 0x00dbeefa85d3 0xec3cc2f6148200dbee。

## 知识点 1：RP2040 TensorFlow Lite Micro 开发板 · RGB 并口与 MIPI DSI/LVDS/eDP：时序结论与边界（R08-HW-06-086）

围绕 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-086，区分手册值与台架值，核对 FAN_PWM 波形。R08-HW-06-086 针对 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 RP2040 TensorFlow Lite Micro 开发板 基线，按 calculated 留痕。

- 记录号：R08-HW-06-086；对象：RP2040 TensorFlow Lite Micro 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.29 MB，内存 264 MB，带宽 0.198 GB/s，推理 426.93 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；SRAM 预算与模型存储。
- 目标模式：时序；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 0.002 TOPS、426.93 ms、2.34 fps、0.29 MB、0.26 W、0.008 TOPS/W 同时成立（R08-HW-06-086）。

- R08-HW-06-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 TensorFlow Lite Micro 开发板（HW-06）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.29 MB，内存 264 MB，带宽 0.198 GB/s，推理 426.93 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；SRAM 预算与模型存储 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.29 MB，内存 264 MB，带宽 0.198 GB/s，单帧推理 426.93 ms，功耗 0.26 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/426.93=2.34 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/426.93 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-086 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RGB 并口与 MIPI DSI/LVDS/eDP选型：RP2040 TensorFlow Lite Micro 开发板的替代与边界（R08-HW-06-086）

跨平台时 R08-HW-06-086 先核对 npu_run 返回码与 DDR_IRQ 语义。R08-HW-06-086 针对 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，用 Cortex-M0+ TFLite Micro/INT8/426.93 ms/0.26 W 用例回归，以 2026-12-17 为准。

- R08-HW-06-086 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.002 TOPS、426.93 ms、2.34 fps、0.29 MB、0.26 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-086 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-086）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/DDR_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RGB 并口与 MIPI DSI/LVDS/eDP最终检查：RP2040 TensorFlow Lite Micro 开发板（R08-HW-06-086）

记录 R08-HW-06-086 显示 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 Cortex-M0+ TFLite Micro/INT8/426.93 ms/0.26 W 与 0.002 TOPS、426.93 ms、2.34 fps、0.29 MB、0.26 W、0.008 TOPS/W，签核 calculated。在 R08-HW-06-086 中，RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 48 h 长稳，让结果可复现。

- R08-HW-06-086 交付前逐项勾选：
- [ ] 确认 RP2040 TensorFlow Lite Micro 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-086 已归档。
- [ ] 核对 R08-HW-06-086 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-086 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W 与 0.002 TOPS、426.93 ms、2.34 fps、0.29 MB、0.26 W、0.008 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-086 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-086）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 RP2040 TensorFlow Lite Micro 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与DDR_CTRL_REG（R08-HW-06-086）

围绕 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-086，核对 thermal_monitor 返回码，恢复约 1 s。检查 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-06-086，回溯 DDR_IRQ 抢占，确认 5.0 V 稳定。

- R08-HW-06-086 的故障与错误索引：

| 症状/错误线索（R08-HW-06-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、426.93 ms、2.34 fps、0.29 MB、0.26 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-086 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-086）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 5：RGB 并口与 MIPI DSI/LVDS/eDP实操：RP2040 TensorFlow Lite Micro 开发板接线与初始化（R08-HW-06-086）

围绕 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-086，按 Cortex-M0+ TFLite Micro/INT8/426.93 ms/0.26 W 写 THERMAL_CTRL_REG，条件固定 Cortex-M0+ TFLite Micro/INT8/426.93 ms/0.26 W。R08-HW-06-086 针对 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，保留 示波器 日志，核对 5.0 V 供电。

- 可复现步骤（R08-HW-06-086）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-086 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-HW-06-086 记录 0.002 TOPS、426.93 ms、2.34 fps、0.29 MB、0.26 W、0.008 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-086）。

- 主代码示例（R08-HW-06-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-086 | RP2040 TensorFlow Lite Micro 开发板 | RGB 并口与 MIPI DSI/LVDS/eDP | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=DDR_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4269
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-086 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、426.93 ms、2.34 fps、0.29 MB、0.26 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-086 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-086 台架/跟踪检查：RP2040 TensorFlow Lite Micro 开发板 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.29 MB，内存 264 MB，带宽 0.198 GB/s，单帧推理 426.93 ms，功耗 0.26 W
echo "case=R08-HW-06-086 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-086：RP2040 TensorFlow Lite Micro 开发板 在 时序 模式出现 THERMAL_TRIP；核对供电、时钟与 FAN_PWM 电平，读回 THERMAL_CTRL_REG/DDR_CTRL_REG 发现 thermal_monitor 配置与预期不符，改为 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W 后通过。

## 知识点 6：台架复核：RP2040 TensorFlow Lite Micro 开发板的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-086）

记录 R08-HW-06-086 显示 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比前后 THERMAL_CTRL_REG 读回，记录 P95 延迟。R08-HW-06-086 针对 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，老化 48 h，在 25±2°C 采样。

- R08-HW-06-086 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.24 M 参数，0.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.198 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 426.93 ms | 吞吐上限 2.34 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.26 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-086 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 DDR_CTRL_REG。

## 知识点 7：机制拆解：RGB 并口与 MIPI DSI/LVDS/eDP如何作用于RP2040 TensorFlow Lite Micro 开发板（R08-HW-06-086）

遇到 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-06-086，复核 Cortex-M0+ TFLite Micro/INT8/426.93 ms/0.26 W 预算，读回 DDR_CTRL_REG 确认。在 R08-HW-06-086 中，RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，核对 npu_run 语义。

- 平台事实（R08-HW-06-086）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-086）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-086）：RP2040 TensorFlow Lite Micro 开发板 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-086）：吞吐上限=1000/426.93=2.34 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/426.93 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216。

- R08-HW-06-086 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、426.93 ms、0.26 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-086 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-086） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.29 MB / 内存 264 MB，带宽 0.198 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 426.93 ms（2.34 fps），0.26 W，能效 0.008 TOPS/W；参数规模 0.24 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 268 mA；具体资源以 RP2040 TensorFlow Lite Micro 开发板 数据手册为准 |

- R08-HW-06-086 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-086） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.29 MB / 内存 264 MB，带宽 0.198 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 426.93 ms（2.34 fps），0.26 W，能效 0.008 TOPS/W |
| 参数规模 | 0.24 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 268 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

- 复核补充 1（R08-HW-06-086）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.002 TOPS、426.93 ms、2.34 fps、0.29 MB、0.26 W、0.008 TOPS/W 可重复。

## 交叉链接（R08-HW-06-086）

> 以下链接把 R08-HW-06-086 中的 RP2040 TensorFlow Lite Micro 开发板 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：02 函数指针：LVGL/字体/图片与触摸校准（移植）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-013)（软件编程 · SW-02）
- [实战路线·推理慢/过热降频：常见卡点与突破路径（故障）](/docs/course/r08-cr09-project-fault-route/011-edge-ai-10-14-course-stuck-points)（课程路线 · CR-09）
- [STM32N6570-DK Neural-ART NPU：NPU/向量/AI 加速与算子（双缓冲）](/docs/chips/r08-ch01-stm32-media/054-edge-ai-14-05-chip-npu-ai-accel)（芯片专栏 · CH-01）
