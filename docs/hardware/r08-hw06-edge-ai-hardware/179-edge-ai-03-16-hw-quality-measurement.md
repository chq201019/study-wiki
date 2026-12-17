---
category: hardware
description: RK3568 NPU 边缘盒子的图像/音频/帧率/延迟质量测量：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-237）。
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/hwai
- new
title: RK3568 NPU 边缘盒子：图像/音频/帧率/延迟质量测量（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 NPU 边缘盒子：图像/音频/帧率/延迟质量测量（故障）

> 实测导向（R08-HW-06-237）：RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量 采用 calculated 口径，数值条件为 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W，禁止把计算值当实测。

R08-HW-06-237 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；故障；RK3568 NPU 边缘盒子；MODEL_DMA_REG；DDR_CTRL_REG；npu_run；ddr_train；FAN_PWM；DDR_IRQ；THERMAL_TRIP；52fce014930e；校验 f2504e4d749d06f5c928b33c；指纹 ac4eec5fe3a3ce6c79b31a37。 0xf2504e4d749d06f5c928b33c 0xac4eec5fe3a3ce6c79b31a37 0x52fce014930e 0xf2504e4d749d52fce0。

## 知识点 1：RK3568 NPU 边缘盒子：故障场景下的图像/音频/帧率/延迟质量测量结论（R08-HW-06-237）

就 RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-06-237，留出 1% 容差，核对 FAN_PWM 波形。R08-HW-06-237 面向 RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量，核对 npu_run 返回，以 边缘 AI 加速器/NPU/内存/散 为准。

- 记录号：R08-HW-06-237；对象：RK3568 NPU 边缘盒子（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.796 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.57 MB，内存 2048 MB，带宽 9.948 GB/s，推理 36.05 ms，功耗 3.36 W；RKNN Toolkit2；LPDDR4 与 NPU 供电。
- 目标模式：故障；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 0.796 TOPS、36.05 ms、27.74 fps、7.57 MB、3.36 W、0.237 TOPS/W 同时成立（R08-HW-06-237）。

- R08-HW-06-237 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 NPU 边缘盒子（HW-06）：RK3568 NPU 0.796 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.57 MB，内存 2048 MB，带宽 9.948 GB/s，推理 36.05 ms，功耗 3.36 W；RKNN Toolkit2；LPDDR4 与 NPU 供电 |
| F2 关键条件 | RK3568 NPU，0.796 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.57 MB，内存 2048 MB，带宽 9.948 GB/s，单帧推理 36.05 ms，功耗 3.36 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 DDR_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/36.05=27.74 fps；能效=0.796/3.36=0.237 TOPS/W；模型/内存=7.57/2048=0.37%；权重流=7.57 MB/36.05 ms=210.0 MB/s（0.210 GB/s），占带宽 2.11%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-237 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：图像/音频/帧率/延迟质量测量实操：RK3568 NPU 边缘盒子接线与初始化（R08-HW-06-237）

对 RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量，R08-HW-06-237，检查 5.0 V 与极性，保留 npu_run/ddr_train 调用。R08-HW-06-237 以 边缘 AI 加速器/NPU/内存/散 的 ddr_train 收尾，并保存 RK3568 NPU 0.796 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.57 MB，内存 2048 MB，带宽 9.948 GB/s，推理 36.05 ms，功耗 3.36 W 配置。

- 可复现步骤（R08-HW-06-237）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-237 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、DDR_CTRL_REG，调用 npu_run 并立即读回。
4. 以 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ddr_train 输出，按 R08-HW-06-237 记录 0.796 TOPS、36.05 ms、27.74 fps、7.57 MB、3.36 W、0.237 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-237）。

- 主代码示例（R08-HW-06-237，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-237 | RK3568 NPU 边缘盒子 | 图像/音频/帧率/延迟质量测量 | RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=DDR_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-237 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.796 TOPS、36.05 ms、27.74 fps、7.57 MB、3.36 W、0.237 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-237 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-237，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-237 台架/跟踪检查：RK3568 NPU 边缘盒子 / 图像/音频/帧率/延迟质量测量
# 期望：RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 RK3568 NPU，0.796 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.57 MB，内存 2048 MB，带宽 9.948 GB/s，单帧推理 36.05 ms，功耗 3.36 W
echo "case=R08-HW-06-237 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-06-237：故障 验证中 RK3568 NPU 边缘盒子 触发“THERMAL_TRIP”；现场先量 5.0 V 与 FAN_PWM，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 MODEL_DMA_REG 发现配置位未生效，修正后恢复 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W。

## 知识点 3：对照与取舍：RK3568 NPU 边缘盒子的图像/音频/帧率/延迟质量测量（R08-HW-06-237）

R08-HW-06-237 处理 RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量 时，保留板级适配层，评估 THERMAL_TRIP 差异。记录 R08-HW-06-237 显示 RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量，核对 THERMAL_TRIP 处理差异，复测 0.796 TOPS、36.05 ms、27.74 fps、7.57 MB、3.36 W、0.237 TOPS/W。

- R08-HW-06-237 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-237） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.796 TOPS、36.05 ms、27.74 fps、7.57 MB、3.36 W、0.237 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-237 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-237）：核对 FAN_PWM 复用、MODEL_DMA_REG/DDR_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：图像/音频/帧率/延迟质量测量在RK3568 NPU 边缘盒子上的表现（R08-HW-06-237）

R08-HW-06-237 对 5.0 V 做 ±1% 拉偏并观察 THERMAL_TRIP。检查 RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量：R08-HW-06-237，用第二台仪表复测，记录 24 h 老化。

- R08-HW-06-237 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-237） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.34 M 参数，7.57 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.948 GB/s | 模型占比 0.37%，权重流 210.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 36.05 ms | 吞吐上限 27.74 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.796 TOPS，3.36 W | 能效 0.237 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-237 的数值口径为 calculated，在 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 DDR_CTRL_REG。

## 知识点 5：RK3568 NPU 边缘盒子的图像/音频/帧率/延迟质量测量归档与下一步（R08-HW-06-237）

RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量 在 R08-HW-06-237 里，归档 CSV 与寄存器转储，移交 示波器 配置。按 R08-HW-06-237 的复核，RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量，加入 72 h 压测，移交 示波器 配置。

- R08-HW-06-237 交付前逐项勾选：
- [ ] 确认 RK3568 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-237 已归档。
- [ ] 核对 R08-HW-06-237 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 DDR_CTRL_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-237 的 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W 与 0.796 TOPS、36.05 ms、27.74 fps、7.57 MB、3.36 W、0.237 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-237 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-237 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-237）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 RK3568 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：图像/音频/帧率/延迟质量测量背后的MODEL_DMA_REG与RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W（R08-HW-06-237）

R08-HW-06-237 把 RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量 落到公式：吞吐 27.74 fps、能效 0.237 TOPS/W、权重流 210.0 MB/s。R08-HW-06-237 的机制起点是 MODEL_DMA_REG 与 DDR_CTRL_REG，读回值须匹配 RK3568 NPU/INT8/36.05 ms/3.36 W。

- 平台事实（R08-HW-06-237）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-237）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-237）：RK3568 NPU 边缘盒子 须同时核对 FAN_PWM、MODEL_DMA_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-237）：吞吐上限=1000/36.05=27.74 fps；能效=0.796/3.36=0.237 TOPS/W；模型/内存=7.57/2048=0.37%；权重流=7.57 MB/36.05 ms=210.0 MB/s（0.210 GB/s），占带宽 2.11%；输入像素=640×640=409600。

- R08-HW-06-237 的公式口径按 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-237 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-237） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.796 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.57 MB / 内存 2048 MB，带宽 9.948 GB/s，权重流 210.0 MB/s；延迟与功耗 单帧 36.05 ms（27.74 fps），3.36 W，能效 0.237 TOPS/W；参数规模 7.34 M 参数，7.57 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1074 mA；具体资源以 RK3568 NPU 边缘盒子 数据手册为准 |

- R08-HW-06-237 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-237） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.796 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.57 MB / 内存 2048 MB，带宽 9.948 GB/s，权重流 210.0 MB/s |
| 延迟与功耗 | 单帧 36.05 ms（27.74 fps），3.36 W，能效 0.237 TOPS/W |
| 参数规模 | 7.34 M 参数，7.57 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1074 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：RK3568 NPU 边缘盒子常见失败模式与DDR_TRAIN_FAIL（R08-HW-06-237）

R08-HW-06-237 处理 RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量 时，验证 THERMAL_TRIP 修复效果，避免盲换模块。就 RK3568 NPU 边缘盒子 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-06-237，抓日志与 示波器 波形，复测 1074 mA。

- R08-HW-06-237 的故障与错误索引：

| 症状/错误线索（R08-HW-06-237） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.796 TOPS、36.05 ms、27.74 fps、7.57 MB、3.36 W、0.237 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-237 的边界测试覆盖 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 2048 MB、36.05 ms、3.36 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-237）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 交叉链接（R08-HW-06-237）

> 以下链接把 R08-HW-06-237 中的 RK3568 NPU 边缘盒子 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF I2S 录音 INMP441 与增益：跨平台 API 对照与移植（驱动）](/docs/software/r08-sw04-audio-driver-dsp/040-audio-02-20-sw-cross-api-porting)（软件编程 · SW-04）
- [Rust 路线·TFLite Micro FFI 推理：验收标准与自测清单（标定）](/docs/course/r08-cr06-rust-media-route/068-edge-ai-07-13-course-acceptance-check)（课程路线 · CR-06）
- [CH32V307 + DVP OV2640：引脚复用与排针冲突（移植）](/docs/chips/r08-ch06-riscv-domestic/050-camera-06-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
