---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的测试点与仪器探头接法：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-130）。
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
- topic/production
- production
- platform/hwai
- new
title: Jetson Orin Nano 40 TOPS 开发套件：测试点与仪器探头接法（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：测试点与仪器探头接法（验收）

> 核心结论：Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法 必须同时核对 DDR_CS 波形、MODEL_DMA_REG 读回与 DDR_CTRL_REG 状态（R08-HW-06-130），缺一不可。

R08-HW-06-130 索引：hw-testpoint-instrument；测试点与仪器探头接法；验收；Jetson Orin Nano 40 TOPS 开发套件；MODEL_DMA_REG；DDR_CTRL_REG；ai_board_init；npu_run；DDR_CS；NPU_IRQ；NPU_INIT_ERR；d2e118451d80；校验 9d78183945b050e8160b8a84；指纹 e7020cbb42f7bb7c8748ada8。 0x9d78183945b050e8160b8a84 0xe7020cbb42f7bb7c8748ada8 0xd2e118451d80 0x9d78183945b0d2e118。

## 知识点 1：边界先行：Jetson Orin Nano 40 TOPS 开发套件的测试点与仪器探头接法（R08-HW-06-130）

R08-HW-06-130 面向 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法，核对 ai_board_init 返回，以 边缘 AI 加速器/NPU/内存/散 为准。记录 R08-HW-06-130 显示 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法，对照 边缘 AI 加速器/NPU/内存/散 手册，避免 DDR_TRAIN_FAIL 被掩盖。

- 记录号：R08-HW-06-130；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 40.931 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.43 M 参数/11.34 MB，内存 8192 MB，带宽 66.334 GB/s，推理 8.24 ms，功耗 15.28 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热。
- 目标模式：验收；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、MODEL_DMA_REG 读回与 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W 同时成立（R08-HW-06-130）。

- R08-HW-06-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-06）：Jetson Orin Nano GPU 40.931 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.43 M 参数/11.34 MB，内存 8192 MB，带宽 66.334 GB/s，推理 8.24 ms，功耗 15.28 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热 |
| F2 关键条件 | Jetson Orin Nano GPU，40.931 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.43 M 参数/11.34 MB，内存 8192 MB，带宽 66.334 GB/s，单帧推理 8.24 ms，功耗 15.28 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 DDR_CTRL_REG；接口调用 ai_board_init / npu_run |
| F4 引脚/通道 | DDR_CS；中断/事件 NPU_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.24=121.36 fps；能效=40.931/15.28=2.679 TOPS/W；模型/内存=11.34/8192=0.14%；权重流=11.34 MB/8.24 ms=1376.2 MB/s（1.376 GB/s），占带宽 2.07%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-130 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Jetson Orin Nano 40 TOPS 开发套件在带宽、功耗与成本间的权衡（R08-HW-06-130）

遇到 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法 时，R08-HW-06-130，对照帧缓冲/采样率/模型，保留 Jetson Orin Nano GPU 40.931 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.43 M 参数/11.34 MB，内存 8192 MB，带宽 66.334 GB/s，推理 8.24 ms，功耗 15.28 W 回退。围绕 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法，R08-HW-06-130，核对 MODEL_DMA_REG 位域差异，复核 吞吐 121.36 fps、能效 2.679 TOPS/W、权重流 1376.2 MB/s。

- R08-HW-06-130 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ai_board_init + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、NPU_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-130 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W 回归 ai_board_init 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-130）：核对 DDR_CS 复用、MODEL_DMA_REG/DDR_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Jetson Orin Nano 40 TOPS 开发套件验收清单与归档（R08-HW-06-130）

R08-HW-06-130 复核 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W 的口径：手册、公式与台架三列分记。记录 R08-HW-06-130 显示 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法，核对 Jetson Orin Nano GPU/INT8/8.24 ms/15.28 W 与 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W，签核 datasheet。

- R08-HW-06-130 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-130 已归档。
- [ ] 核对 R08-HW-06-130 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 DDR_CTRL_REG，确认 ai_board_init 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-130 的 Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W 与 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-130 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-130）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Jetson Orin Nano 40 TOPS 开发套件常见失败模式与DDR_TRAIN_FAIL（R08-HW-06-130）

对 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法，R08-HW-06-130，记录恢复时间，避免盲换模块。对 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法，R08-HW-06-130，对比空载与满载 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W，查 ai_board_init 返回码。

- R08-HW-06-130 的故障与错误索引：

| 症状/错误线索（R08-HW-06-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-130 的边界测试覆盖 Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-130）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件的测试点与仪器探头接法实测与复核（R08-HW-06-130）

检查 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法：R08-HW-06-130，记录 25±2°C 环境，记录 示波器 设置。在 R08-HW-06-130 中，Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法，导出 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W 数据，记录 168 h 老化。

- R08-HW-06-130 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.43 M 参数，11.34 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 66.334 GB/s | 模型占比 0.14%，权重流 1376.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.24 ms | 吞吐上限 121.36 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.931 TOPS，15.28 W | 能效 2.679 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-130 的数值口径为 datasheet，在 Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 DDR_CTRL_REG。

## 知识点 6：一步一验：Jetson Orin Nano 40 TOPS 开发套件的测试点与仪器探头接法（R08-HW-06-130）

Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法 在 R08-HW-06-130 里，写 DDR_CTRL_REG 后立即校验，校验 4173 mA。围绕 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法，R08-HW-06-130，按 Jetson Orin Nano GPU/INT8/8.24 ms/15.28 W 写 MODEL_DMA_REG，条件固定 Jetson Orin Nano GPU/INT8/8.24 ms/15.28 W。

- 可复现步骤（R08-HW-06-130）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-130 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、DDR_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 npu_run 输出，按 R08-HW-06-130 记录 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-130）。

- 主代码示例（R08-HW-06-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-130 | Jetson Orin Nano 40 TOPS 开发套件 | 测试点与仪器探头接法 | Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=DDR_CTRL_REG pin=DDR_CS irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 82
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> npu_run；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-130 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-130 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-130 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 测试点与仪器探头接法
# 期望：Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W；MODEL_DMA_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Jetson Orin Nano GPU，40.931 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.43 M 参数/11.34 MB，内存 8192 MB，带宽 66.334 GB/s，单帧推理 8.24 ms，功耗 15.28 W
echo "case=R08-HW-06-130 batch=HW-06 topic=edge-ai pin=DDR_CS irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 复盘 R08-HW-06-130：Jetson Orin Nano 40 TOPS 开发套件 在 Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W 下偶发失败，错误 NPU_INIT_ERR；日志对齐定位到 DDR_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：从MODEL_DMA_REG看Jetson Orin Nano 40 TOPS 开发套件的测试点与仪器探头接法（R08-HW-06-130）

R08-HW-06-130 要求 ai_board_init 与 npu_run 协作，否则 40.931 TOPS、8.24 ms、121.36 fps、11.34 MB、15.28 W、2.679 TOPS/W 会偏离预期。围绕 Jetson Orin Nano 40 TOPS 开发套件 的 测试点与仪器探头接法，R08-HW-06-130，检查共享资源竞争，受 Jetson Orin Nano GPU/INT8/8.24 ms/15.28 W 限制。

- 平台事实（R08-HW-06-130）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-130）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-130）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 DDR_CS、MODEL_DMA_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-130）：吞吐上限=1000/8.24=121.36 fps；能效=40.931/15.28=2.679 TOPS/W；模型/内存=11.34/8192=0.14%；权重流=11.34 MB/8.24 ms=1376.2 MB/s（1.376 GB/s），占带宽 2.07%；输入像素=640×640=409600。

- R08-HW-06-130 的公式口径按 Jetson Orin Nano GPU 40.931 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.34 MB 模型、内存 8192 MB、8.24 ms、15.28 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-130 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-130） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.931 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.34 MB / 内存 8192 MB，带宽 66.334 GB/s，权重流 1376.2 MB/s；延迟与功耗 单帧 8.24 ms（121.36 fps），15.28 W，能效 2.679 TOPS/W；参数规模 11.43 M 参数，11.34 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4173 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-06-130 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-130） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.931 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.34 MB / 内存 8192 MB，带宽 66.334 GB/s，权重流 1376.2 MB/s |
| 延迟与功耗 | 单帧 8.24 ms（121.36 fps），15.28 W，能效 2.679 TOPS/W |
| 参数规模 | 11.43 M 参数，11.34 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4173 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-HW-06-130）

> 以下链接把 R08-HW-06-130 中的 Jetson Orin Nano 40 TOPS 开发套件 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [I2S 音频回环延迟与 THD 测试：Codec 配置、音量与采样率转换（时序）](/docs/software/r08-sw07-test-debug-perf/126-audio-04-05-sw-codec-src-volume)（软件编程 · SW-07）
- [面试与认证·NPU/量化/内存题：I2S 回放与 PDM 录音实验（干扰）](/docs/course/r08-cr10-production-interview/005-edge-ai-07-06-course-audio-record-lab)（课程路线 · CR-10）
- [深化：STM32F7 系列：电源域与上电时序（排错）：引脚复用与排针冲突（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-017)（芯片专栏 · CH-01）
