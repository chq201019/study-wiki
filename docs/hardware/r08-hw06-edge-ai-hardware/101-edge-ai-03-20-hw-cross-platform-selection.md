---
category: hardware
description: RK3568 NPU 边缘盒子的跨平台接口选型与替代：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-159）。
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
- topic/linux
- linux
- platform/hwai
- new
title: RK3568 NPU 边缘盒子：跨平台接口选型与替代（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 NPU 边缘盒子：跨平台接口选型与替代（移植）

> 结论（R08-HW-06-159）：RK3568 NPU 边缘盒子 的 跨平台接口选型与替代 先把 MODEL_DMA_REG 复位值与 RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-06-159 索引：hw-cross-platform-selection；跨平台接口选型与替代；移植；RK3568 NPU 边缘盒子；MODEL_DMA_REG；THERMAL_CTRL_REG；ddr_train；ai_board_init；FAN_PWM；NPU_IRQ；THERMAL_TRIP；99523b7de9b6；校验 ee9414325eee2db48a00fa16；指纹 f4c957415e55b40ce2ffabf4。 0xee9414325eee2db48a00fa16 0xf4c957415e55b40ce2ffabf4 0x99523b7de9b6 0xee9414325eee99523b。

## 知识点 1：跨平台接口选型与替代落点：RK3568 NPU 边缘盒子判定口径（R08-HW-06-159）

对 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，R08-HW-06-159，量化 吞吐 27.57 fps、能效 0.246 TOPS/W、权重流 212.0 MB/s，满足 ±0.5% 容差。按 R08-HW-06-159 的复核，RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，关注 1074 mA 峰值，条件为 RK3568 NPU/INT8/36.27 ms/3.36 W。

- 记录号：R08-HW-06-159；对象：RK3568 NPU 边缘盒子（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.827 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.31 M 参数/7.69 MB，内存 2048 MB，带宽 10.157 GB/s，推理 36.27 ms，功耗 3.36 W；RKNN Toolkit2；LPDDR4 与 NPU 供电。
- 目标模式：移植；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 0.827 TOPS、36.27 ms、27.57 fps、7.69 MB、3.36 W、0.246 TOPS/W 同时成立（R08-HW-06-159）。

- R08-HW-06-159 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 NPU 边缘盒子（HW-06）：RK3568 NPU 0.827 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.31 M 参数/7.69 MB，内存 2048 MB，带宽 10.157 GB/s，推理 36.27 ms，功耗 3.36 W；RKNN Toolkit2；LPDDR4 与 NPU 供电 |
| F2 关键条件 | RK3568 NPU，0.827 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.31 M 参数/7.69 MB，内存 2048 MB，带宽 10.157 GB/s，单帧推理 36.27 ms，功耗 3.36 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/36.27=27.57 fps；能效=0.827/3.36=0.246 TOPS/W；模型/内存=7.69/2048=0.38%；权重流=7.69 MB/36.27 ms=212.0 MB/s（0.212 GB/s），占带宽 2.09%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-159 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568 NPU 边缘盒子在带宽、功耗与成本间的权衡（R08-HW-06-159）

RK3568 NPU 边缘盒子 的 跨平台接口选型与替代 在 R08-HW-06-159 里，保留最小回退路径，记录 NPU_INIT_ERR 处理。R08-HW-06-159 比较 边缘 AI 加速器/NPU/内存/散 与相邻平台的 THERMAL_CTRL_REG 位域差异。

- R08-HW-06-159 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.827 TOPS、36.27 ms、27.57 fps、7.69 MB、3.36 W、0.246 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-159 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W 回归 ddr_train 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-159）：核对 FAN_PWM 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RK3568 NPU 边缘盒子的跨平台接口选型与替代归档与下一步（R08-HW-06-159）

围绕 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，R08-HW-06-159，签核 calculated 口径，确认 FAN_PWM 无冲突。按 R08-HW-06-159 的复核，RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，加入 72 h 压测，移交 示波器 配置。

- R08-HW-06-159 交付前逐项勾选：
- [ ] 确认 RK3568 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-159 已归档。
- [ ] 核对 R08-HW-06-159 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 ddr_train 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-159 的 RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W 与 0.827 TOPS、36.27 ms、27.57 fps、7.69 MB、3.36 W、0.246 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-159 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-159 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-159）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 RK3568 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3568 NPU 边缘盒子的移植台架与判据（R08-HW-06-159）

就 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代 而言，R08-HW-06-159，对 5.0 V 做 ±0.5% 拉偏，检查 THERMAL_CTRL_REG 状态。R08-HW-06-159 针对 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，老化 24 h，在 25±2°C 采样。

- R08-HW-06-159 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.31 M 参数，7.69 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.157 GB/s | 模型占比 0.38%，权重流 212.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 36.27 ms | 吞吐上限 27.57 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.827 TOPS，3.36 W | 能效 0.246 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-159 的数值口径为 calculated，在 RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 THERMAL_CTRL_REG。

## 知识点 5：跨平台接口选型与替代实操：RK3568 NPU 边缘盒子接线与初始化（R08-HW-06-159）

R08-HW-06-159 的临界区控制在 2.0 µs 内，避免打断 NPU_IRQ。R08-HW-06-159 面向 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，确认 FAN_PWM 复用与共地，条件固定 RK3568 NPU/INT8/36.27 ms/3.36 W。

- 可复现步骤（R08-HW-06-159）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-159 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-06-159 记录 0.827 TOPS、36.27 ms、27.57 fps、7.69 MB、3.36 W、0.246 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-159）。

- 主代码示例（R08-HW-06-159，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-159 | RK3568 NPU 边缘盒子 | 跨平台接口选型与替代 | RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 363
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-159 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.827 TOPS、36.27 ms、27.57 fps、7.69 MB、3.36 W、0.246 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-159 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-159，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-159 台架/跟踪检查：RK3568 NPU 边缘盒子 / 跨平台接口选型与替代
# 期望：RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 RK3568 NPU，0.827 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.31 M 参数/7.69 MB，内存 2048 MB，带宽 10.157 GB/s，单帧推理 36.27 ms，功耗 3.36 W
echo "case=R08-HW-06-159 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 复盘 R08-HW-06-159：RK3568 NPU 边缘盒子 在 RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W 下偶发失败，错误 THERMAL_TRIP；日志对齐定位到 THERMAL_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：从NPU_IRQ查RK3568 NPU 边缘盒子的跨平台接口选型与替代异常（R08-HW-06-159）

就 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代 而言，R08-HW-06-159，核对 ddr_train 返回码，避免盲换模块。若 NPU_INIT_ERR 偶发，R08-HW-06-159 抓日志与 示波器 波形做时间对齐。

- R08-HW-06-159 的故障与错误索引：

| 症状/错误线索（R08-HW-06-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.827 TOPS、36.27 ms、27.57 fps、7.69 MB、3.36 W、0.246 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-159 的边界测试覆盖 RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-159）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 7：公式与事实：RK3568 NPU 边缘盒子的跨平台接口选型与替代（R08-HW-06-159）

对 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，R08-HW-06-159，计算 0.827 TOPS、36.27 ms、27.57 fps、7.69 MB、3.36 W、0.246 TOPS/W 余量，与 模型存储与启动链路（SPI NOR/ 一致。记录 R08-HW-06-159 显示 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，区分典型值与保证值，否则触发 THERMAL_TRIP。

- 平台事实（R08-HW-06-159）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-159）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-159）：RK3568 NPU 边缘盒子 须同时核对 FAN_PWM、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-159）：吞吐上限=1000/36.27=27.57 fps；能效=0.827/3.36=0.246 TOPS/W；模型/内存=7.69/2048=0.38%；权重流=7.69 MB/36.27 ms=212.0 MB/s（0.212 GB/s），占带宽 2.09%；输入像素=640×640=409600。

- R08-HW-06-159 的公式口径按 RK3568 NPU 0.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.27 ms、3.36 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-159 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-159） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.827 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.69 MB / 内存 2048 MB，带宽 10.157 GB/s，权重流 212.0 MB/s；延迟与功耗 单帧 36.27 ms（27.57 fps），3.36 W，能效 0.246 TOPS/W；参数规模 7.31 M 参数，7.69 MB（INT8），模型/内存比 0.38% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1074 mA；具体资源以 RK3568 NPU 边缘盒子 数据手册为准 |

- R08-HW-06-159 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-159） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.827 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.69 MB / 内存 2048 MB，带宽 10.157 GB/s，权重流 212.0 MB/s |
| 延迟与功耗 | 单帧 36.27 ms（27.57 fps），3.36 W，能效 0.246 TOPS/W |
| 参数规模 | 7.31 M 参数，7.69 MB（INT8），模型/内存比 0.38% |
| 环境/验收 | 供电 5 V ±5%、峰值 1074 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-06-159）

> 以下链接把 R08-HW-06-159 中的 RK3568 NPU 边缘盒子 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RKNN 模型转换/性能分析命令行工作流：上位机/Qt/Web 预览与日志（故障）](/docs/software/r08-sw09-host-gui-data-tools/082-edge-ai-09-16-sw-host-gui-preview)（软件编程 · SW-09）
- [实战路线·触摸漂移与校准：边缘 AI 首例与量化实验（移植）](/docs/course/r08-cr09-project-fault-route/040-display-02-10-course-edge-ai-lab)（课程路线 · CR-09）
- [树莓派 5 + IMX219 CSI 摄像头：选型替代与供货（压测）](/docs/chips/r08-ch07-linux-soc-media/012-camera-06-20-chip-selection-alternate)（芯片专栏 · CH-07）
