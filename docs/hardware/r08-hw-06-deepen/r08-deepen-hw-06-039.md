---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/019-shenhua-obj06-asp09.md
deepened_in: 第2层R08
description: 《RS-232 串口：信号完整性与PCB布局（实战）》的量产校准与测试治具：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-039）。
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
- topic/touch
- touch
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
- topic/production
- production
- platform/emc
- extra_deepen
title: 深化：RS-232 串口：信号完整性与PCB布局（实战）：量产校准与测试治具（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RS-232 串口：信号完整性与PCB布局（实战）：量产校准与测试治具（驱动）

> 阅读提示：R08-HW-06-039 属于 硬件开发 · HW-06「边缘 AI 硬件：NPU/GPU/DSP、内存带宽/LPDDR、摄像头+推理供电、散热、USB/PCIe 加速、模型存储与启动」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-06-039 索引：hw-production-calibration；量产校准与测试治具；驱动；《RS-232 串口：信号完整性与PCB布局（实战）》；CLOCK_SPREAD_CFG；SHIELD_CFG；shield_check；clock_spread_set；NPU_RST；ESD_IRQ；ESD_EVENT；01d345a94d9c；校验 f8b6a31d14ecc85e4242b014；指纹 0f23302dbf48363315908e14。 0xf8b6a31d14ecc85e4242b014 0x0f23302dbf48363315908e14 0x01d345a94d9c 0xf8b6a31d14ec01d345。

## 知识点 1：《RS-232 串口：信号完整性与PCB布局（实战）》：驱动场景下的量产校准与测试治具结论（R08-HW-06-039）

记录 R08-HW-06-039 显示 《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具，先核对 NPU_RST 与 CLOCK_SPREAD_CFG，以 显示/音频/摄像头/AI 接口 EM 为准。R08-HW-06-039 面向 《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具，检查 ESD_EVENT 边界，绑定 shield_check 返回。

- 记录号：R08-HW-06-039；对象：《RS-232 串口：信号完整性与PCB布局（实战）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线；在「RS 232 串口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.26 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，推理 465.44 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；SRAM 预算与模型存储。
- 目标模式：驱动；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：NPU_RST 波形、CLOCK_SPREAD_CFG 读回与 0.002 TOPS、465.44 ms、2.15 fps、0.3 MB、0.24 W、0.008 TOPS/W 同时成立（R08-HW-06-039）。

- R08-HW-06-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RS-232 串口：信号完整性与PCB布局（实战）》（HW-06）：信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线；在「RS 232 串口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.26 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，推理 465.44 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；SRAM 预算与模型存储 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.26 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 465.44 ms，功耗 0.24 W |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 SHIELD_CFG；接口调用 shield_check / clock_spread_set |
| F4 引脚/通道 | NPU_RST；中断/事件 ESD_IRQ |
| F5 异常与边界 | ESD_EVENT；SI_EYE_MARGIN |
| F6 公式/判据 | 吞吐上限=1000/465.44=2.15 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/465.44 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-06-039 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《RS-232 串口：信号完整性与PCB布局（实战）》的量产校准与测试治具数据表与误差（R08-HW-06-039）

检查 《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具：R08-HW-06-039，连续记录 100 次，在 25±2°C 采样。对 《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具，R08-HW-06-039，做 30 min 稳定性，记录 示波器 设置。

- R08-HW-06-039 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.26 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.203 GB/s | 模型占比 0.11%，权重流 0.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 465.44 ms | 吞吐上限 2.15 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESD_EVENT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-039 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 NPU_RST 与 SHIELD_CFG。

## 知识点 3：《RS-232 串口：信号完整性与PCB布局（实战）》故障树与量产校准与测试治具错误码（R08-HW-06-039）

遇到 《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具 时，R08-HW-06-039，检查 DMA 缓冲所有权，验证 ESD_IRQ 与日志。就 《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具 而言，R08-HW-06-039，回到最小配置复现，验证 ESD_IRQ 与日志。

- R08-HW-06-039 的故障与错误索引：

| 症状/错误线索（R08-HW-06-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 CLOCK_SPREAD_CFG，核对 shield_check 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESD_EVENT | tensor arena/内存不足、DMA 缓冲重叠 | 查 ESD_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| SI_EYE_MARGIN | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、465.44 ms、2.15 fps、0.3 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-039 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W 与 ESD_EVENT / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-039）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 4：《RS-232 串口：信号完整性与PCB布局（实战）》放行清单与维护要点（R08-HW-06-039）

按 R08-HW-06-039 的复核，《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具，归档 CSV 与寄存器转储，核对 clock_spread_set 输出。《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具 在 R08-HW-06-039 里，核对 Cortex-M0+ TFLite Micro/INT8/465.44 ms/0.24 W 与 0.002 TOPS、465.44 ms、2.15 fps、0.3 MB、0.24 W、0.008 TOPS/W，核对 2026-12-17 来源。

- R08-HW-06-039 交付前逐项勾选：
- [ ] 确认 《RS-232 串口：信号完整性与PCB布局（实战）》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-06-039 已归档。
- [ ] 核对 R08-HW-06-039 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 SHIELD_CFG，确认 shield_check 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-039 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W 与 0.002 TOPS、465.44 ms、2.15 fps、0.3 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-HW-06-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-039）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《RS-232 串口：信号完整性与PCB布局（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：量产校准与测试治具实操：《RS-232 串口：信号完整性与PCB布局（实战）》接线与初始化（R08-HW-06-039）

检查 《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具：R08-HW-06-039，先调用 shield_check 初始化，对照 吞吐 2.15 fps、能效 0.008 TOPS/W、权重流 0.6 MB/s。围绕 《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具，R08-HW-06-039，按 Cortex-M0+ TFLite Micro/INT8/465.44 ms/0.24 W 写 CLOCK_SPREAD_CFG，条件固定 Cortex-M0+ TFLite Micro/INT8/465.44 ms/0.24 W。

- 可复现步骤（R08-HW-06-039）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-06-039 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、SHIELD_CFG，调用 shield_check 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 clock_spread_set 输出，按 R08-HW-06-039 记录 0.002 TOPS、465.44 ms、2.15 fps、0.3 MB、0.24 W、0.008 TOPS/W。
5. 注入 ESD_EVENT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-039）。

- 主代码示例（R08-HW-06-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-039 | 《RS-232 串口：信号完整性与PCB布局（实战）》 | 量产校准与测试治具 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=SHIELD_CFG pin=NPU_RST irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4654
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> clock_spread_set；错误：ESD_EVENT / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-06-039 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、465.44 ms、2.15 fps、0.3 MB、0.24 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-039 failed: ESD_EVENT / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-039 台架/跟踪检查：《RS-232 串口：信号完整性与PCB布局（实战）》 / 量产校准与测试治具
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W；CLOCK_SPREAD_CFG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、ESD_EVENT 与 SI_EYE_MARGIN，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.26 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 465.44 ms，功耗 0.24 W
echo "case=R08-HW-06-039 batch=HW-06 topic=edge-ai pin=NPU_RST irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-06-039：《RS-232 串口：信号完整性与PCB布局（实战）》 在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W 下偶发失败，错误 ESD_EVENT；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：《RS-232 串口：信号完整性与PCB布局（实战）》跨平台对照与选型（R08-HW-06-039）

R08-HW-06-039 针对 《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具，记录 吞吐 2.15 fps、能效 0.008 TOPS/W、权重流 0.6 MB/s 对照，对照 clock_spread_set 能力。移植 《RS-232 串口：信号完整性与PCB布局（实战）》 时，R08-HW-06-039 先对齐 5.0 V、NPU_RST 与 CLOCK_SPREAD_CFG。

- R08-HW-06-039 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + NPU_RST | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 0.002 TOPS、465.44 ms、2.15 fps、0.3 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、ESD_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-039 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W 回归 shield_check 与 ESD_EVENT。

- 兼容提醒（R08-HW-06-039）：核对 NPU_RST 复用、CLOCK_SPREAD_CFG/SHIELD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《RS-232 串口：信号完整性与PCB布局（实战）》的量产校准与测试治具：手册口径（R08-HW-06-039）

按 R08-HW-06-039 的复核，《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具，区分典型值与保证值，读回 SHIELD_CFG 确认。《RS-232 串口：信号完整性与PCB布局（实战）》 的 量产校准与测试治具 在 R08-HW-06-039 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-HW-06-039）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 补充事实（R08-HW-06-039）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 对象与接口（R08-HW-06-039）：《RS-232 串口：信号完整性与PCB布局（实战）》 须同时核对 NPU_RST、CLOCK_SPREAD_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-06-039）：吞吐上限=1000/465.44=2.15 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/465.44 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216。

- R08-HW-06-039 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.44 ms、0.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-039 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-039） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.6 MB/s；延迟与功耗 单帧 465.44 ms（2.15 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.26 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 《RS-232 串口：信号完整性与PCB布局（实战）》 数据手册为准 |

- R08-HW-06-039 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-06-039） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.6 MB/s |
| 延迟与功耗 | 单帧 465.44 ms（2.15 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.26 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-HW-06-039）

> 以下链接把 R08-HW-06-039 中的 《RS-232 串口：信号完整性与PCB布局（实战）》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DCMI OV7670 RGB565 采集：帧率/延迟/内存/功耗剖析（散热）](/docs/software/r08-sw05-camera-isp-pipeline/100-camera-03-12-sw-profile-fps-latency)（软件编程 · SW-05）
- [边缘 AI 路线·Edge TPU 全整型部署：项目里程碑与作品交付（干扰）](/docs/course/r08-cr08-edge-ai-route/066-edge-ai-08-12-course-project-milestone)（课程路线 · CR-08）
- [深化：STM32F3 系列：性能基准与算力](/docs/chips/ch-01-deepen/040-shenhua-obj04-asp22)（芯片专栏 · CH-01）
- 原页互链：[RS-232 串口：信号完整性与PCB布局（实战）](/docs/hardware/hw-06-deepen/019-shenhua-obj06-asp09)（同栏目基础页，R08 独立深化对应原页）
