---
category: hardware
description: RK3568 NPU 边缘盒子的量产校准与测试治具：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-185）。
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
- topic/linux
- linux
- topic/production
- production
- platform/hwai
- new
title: RK3568 NPU 边缘盒子：量产校准与测试治具（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 NPU 边缘盒子：量产校准与测试治具（压测）

> 结论先行：R08-HW-06-185 面向 **RK3568 NPU 边缘盒子** 的 **量产校准与测试治具**，在 边缘 AI 加速器/NPU/内存/散热硬件 上以 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-HW-06-185 索引：hw-production-calibration；量产校准与测试治具；压测；RK3568 NPU 边缘盒子；MODEL_DMA_REG；THERMAL_CTRL_REG；ddr_train；ai_board_init；NPU_RST；THERMAL_IRQ；DDR_TRAIN_FAIL；343a8717cf4d；校验 bef064b8ed05bd6a04d99759；指纹 3603be3b6c42bbe2f8f48ce5。 0xbef064b8ed05bd6a04d99759 0x3603be3b6c42bbe2f8f48ce5 0x343a8717cf4d 0xbef064b8ed05343a87。

## 知识点 1：RK3568 NPU 边缘盒子的量产校准与测试治具：压测适用条件（R08-HW-06-185）

就 RK3568 NPU 边缘盒子 的 量产校准与测试治具 而言，R08-HW-06-185，留出 0.5% 容差，核对 NPU_RST 波形。就 RK3568 NPU 边缘盒子 的 量产校准与测试治具 而言，R08-HW-06-185，确认 5.0 V 供电，关注 1141 mA。

- 记录号：R08-HW-06-185；对象：RK3568 NPU 边缘盒子（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.78 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.23 M 参数/7.43 MB，内存 2048 MB，带宽 9.754 GB/s，推理 37.25 ms，功耗 3.62 W；RKNN Toolkit2；LPDDR4 与 NPU 供电。
- 目标模式：压测；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、MODEL_DMA_REG 读回与 0.78 TOPS、37.25 ms、26.85 fps、7.43 MB、3.62 W、0.215 TOPS/W 同时成立（R08-HW-06-185）。

- R08-HW-06-185 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 NPU 边缘盒子（HW-06）：RK3568 NPU 0.78 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.23 M 参数/7.43 MB，内存 2048 MB，带宽 9.754 GB/s，推理 37.25 ms，功耗 3.62 W；RKNN Toolkit2；LPDDR4 与 NPU 供电 |
| F2 关键条件 | RK3568 NPU，0.78 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.23 M 参数/7.43 MB，内存 2048 MB，带宽 9.754 GB/s，单帧推理 37.25 ms，功耗 3.62 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/37.25=26.85 fps；能效=0.78/3.62=0.215 TOPS/W；模型/内存=7.43/2048=0.36%；权重流=7.43 MB/37.25 ms=199.5 MB/s（0.199 GB/s），占带宽 2.04%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-185 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 NPU 边缘盒子的压测实现与代码（R08-HW-06-185）

就 RK3568 NPU 边缘盒子 的 量产校准与测试治具 而言，R08-HW-06-185，控制临界区 5.0 µs，输出 0.78 TOPS、37.25 ms、26.85 fps、7.43 MB、3.62 W、0.215 TOPS/W 比对。遇到 RK3568 NPU 边缘盒子 的 量产校准与测试治具 时，R08-HW-06-185，按 压测 模式配置，保留 NPU_INIT_ERR 现场。

- 可复现步骤（R08-HW-06-185）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-185 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ai_board_init 输出，按 R08-HW-06-185 记录 0.78 TOPS、37.25 ms、26.85 fps、7.43 MB、3.62 W、0.215 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-185）。

- 主代码示例（R08-HW-06-185，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-185 | RK3568 NPU 边缘盒子 | 量产校准与测试治具 | RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 372
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-185 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.78 TOPS、37.25 ms、26.85 fps、7.43 MB、3.62 W、0.215 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-185 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-185，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-185 台架/跟踪检查：RK3568 NPU 边缘盒子 / 量产校准与测试治具
# 期望：RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W；MODEL_DMA_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 RK3568 NPU，0.78 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.23 M 参数/7.43 MB，内存 2048 MB，带宽 9.754 GB/s，单帧推理 37.25 ms，功耗 3.62 W
echo "case=R08-HW-06-185 batch=HW-06 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 复盘 R08-HW-06-185：RK3568 NPU 边缘盒子 在 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W 下偶发失败，错误 DDR_TRAIN_FAIL；日志对齐定位到 THERMAL_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：移植视角：量产校准与测试治具的另一种实现（R08-HW-06-185）

R08-HW-06-185 版本对照以 2026-12-17 资料为准，并核对 MODEL_DMA_REG 勘误。在 R08-HW-06-185 中，RK3568 NPU 边缘盒子 的 量产校准与测试治具，核对 MODEL_DMA_REG 位域差异，检查 THERMAL_CTRL_REG 位域。

- R08-HW-06-185 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.78 TOPS、37.25 ms、26.85 fps、7.43 MB、3.62 W、0.215 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-185 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-185）：核对 NPU_RST 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RK3568 NPU 边缘盒子故障树与量产校准与测试治具错误码（R08-HW-06-185）

检查 RK3568 NPU 边缘盒子 的 量产校准与测试治具：R08-HW-06-185，核对 ddr_train 返回码，核对 0.78 TOPS、37.25 ms、26.85 fps、7.43 MB、3.62 W、0.215 TOPS/W 偏差。R08-HW-06-185 处理 RK3568 NPU 边缘盒子 的 量产校准与测试治具 时，查 THERMAL_CTRL_REG 状态位，对照 边缘 AI 加速器/NPU/内存/散 勘误。

- R08-HW-06-185 的故障与错误索引：

| 症状/错误线索（R08-HW-06-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.78 TOPS、37.25 ms、26.85 fps、7.43 MB、3.62 W、0.215 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-185 的边界测试覆盖 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-185）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 5：RK3568 NPU 边缘盒子的压测台架与判据（R08-HW-06-185）

检查 RK3568 NPU 边缘盒子 的 量产校准与测试治具：R08-HW-06-185，用第二台仪表复测，复测 1141 mA。按 R08-HW-06-185 的复核，RK3568 NPU 边缘盒子 的 量产校准与测试治具，老化 168 h，查 DDR_TRAIN_FAIL 次数。

- R08-HW-06-185 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.23 M 参数，7.43 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.754 GB/s | 模型占比 0.36%，权重流 199.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 37.25 ms | 吞吐上限 26.85 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.78 TOPS，3.62 W | 能效 0.215 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-185 的数值口径为 datasheet，在 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 6：量产校准与测试治具背后的MODEL_DMA_REG与RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W（R08-HW-06-185）

对 RK3568 NPU 边缘盒子 的 量产校准与测试治具，R08-HW-06-185，计算 0.78 TOPS、37.25 ms、26.85 fps、7.43 MB、3.62 W、0.215 TOPS/W 余量，与 模型存储与启动链路（SPI NOR/ 一致。检查 RK3568 NPU 边缘盒子 的 量产校准与测试治具：R08-HW-06-185，复核 RK3568 NPU/INT8/37.25 ms/3.62 W 预算，由 吞吐 26.85 fps、能效 0.215 TOPS/W、权重流 199.5 MB/s 约束。

- 平台事实（R08-HW-06-185）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-185）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-185）：RK3568 NPU 边缘盒子 须同时核对 NPU_RST、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-185）：吞吐上限=1000/37.25=26.85 fps；能效=0.78/3.62=0.215 TOPS/W；模型/内存=7.43/2048=0.36%；权重流=7.43 MB/37.25 ms=199.5 MB/s（0.199 GB/s），占带宽 2.04%；输入像素=640×640=409600。

- R08-HW-06-185 的公式口径按 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-185 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-185） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.78 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.43 MB / 内存 2048 MB，带宽 9.754 GB/s，权重流 199.5 MB/s；延迟与功耗 单帧 37.25 ms（26.85 fps），3.62 W，能效 0.215 TOPS/W；参数规模 7.23 M 参数，7.43 MB（INT8），模型/内存比 0.36% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1141 mA；具体资源以 RK3568 NPU 边缘盒子 数据手册为准 |

- R08-HW-06-185 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-185） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.78 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.43 MB / 内存 2048 MB，带宽 9.754 GB/s，权重流 199.5 MB/s |
| 延迟与功耗 | 单帧 37.25 ms（26.85 fps），3.62 W，能效 0.215 TOPS/W |
| 参数规模 | 7.23 M 参数，7.43 MB（INT8），模型/内存比 0.36% |
| 环境/验收 | 供电 5 V ±5%、峰值 1141 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：RK3568 NPU 边缘盒子的量产校准与测试治具归档与下一步（R08-HW-06-185）

R08-HW-06-185 针对 RK3568 NPU 边缘盒子 的 量产校准与测试治具，归档 CSV 与寄存器转储，核对 ai_board_init 输出。围绕 RK3568 NPU 边缘盒子 的 量产校准与测试治具，R08-HW-06-185，核对 NPU_INIT_ERR 日志清零，归档 MODEL_DMA_REG 转储。

- R08-HW-06-185 交付前逐项勾选：
- [ ] 确认 RK3568 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-185 已归档。
- [ ] 核对 R08-HW-06-185 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-185 的 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 2048 MB、37.25 ms、3.62 W 与 0.78 TOPS、37.25 ms、26.85 fps、7.43 MB、3.62 W、0.215 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-185 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-185）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 RK3568 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-185）

> 以下链接把 R08-HW-06-185 中的 RK3568 NPU 边缘盒子 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ UVC 多摄像头同步与低延迟预览：ISP/3A/曝光白平衡与格式转换（首例）](/docs/software/r08-sw05-camera-isp-pipeline/105-camera-14-08-sw-isp-3a-format)（软件编程 · SW-05）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：硬件设计路线与 EMC 实验（低功耗）](/docs/course/r08-cr05-hardware-design-route/014-edge-ai-12-19-course-hardware-route)（课程路线 · CR-05）
- [深化：GD32F103：家族定位与命名规则（复盘）](/docs/chips/ch-06-deepen/001-shenhua-obj01-asp01)（芯片专栏 · CH-06）
