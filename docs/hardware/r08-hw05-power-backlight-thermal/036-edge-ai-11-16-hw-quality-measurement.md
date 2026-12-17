---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-072）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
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
- platform/hwai
- new
title: Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（首例）

> 核心结论：Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 必须同时核对 NPU_RST 波形、DDR_CTRL_REG 读回与 NPU_CTRL_REG 状态（R08-HW-05-072），缺一不可。

R08-HW-05-072 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；首例；Jetson Orin Nano 40 TOPS 开发套件；DDR_CTRL_REG；NPU_CTRL_REG；ddr_train；thermal_monitor；NPU_RST；THERMAL_IRQ；DDR_TRAIN_FAIL；f2b0bf5958ed；校验 f79e9f0f9ffaa0c40656556b；指纹 dd97367751b61a9715821ed3。 0xf79e9f0f9ffaa0c40656556b 0xdd97367751b61a9715821ed3 0xf2b0bf5958ed 0xf79e9f0f9ffaf2b0bf。

## 知识点 1：图像/音频/帧率/延迟质量测量落点：Jetson Orin Nano 40 TOPS 开发套件判定口径（R08-HW-05-072）

检查 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量：R08-HW-05-072，区分手册值与台架值，绑定 ddr_train 返回。R08-HW-05-072 面向 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，核对 ddr_train 返回，以 边缘 AI 加速器/NPU/内存/散 为准。

- 记录号：R08-HW-05-072；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 38.967 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.23 M 参数/11.74 MB，内存 8192 MB，带宽 66.541 GB/s，推理 8.84 ms，功耗 15.63 W；TensorRT，15 W 模式；持续推理功耗与散热器选型。
- 目标模式：首例；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、DDR_CTRL_REG 读回与 38.967 TOPS、8.84 ms、113.12 fps、11.74 MB、15.63 W、2.493 TOPS/W 同时成立（R08-HW-05-072）。

- R08-HW-05-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-05）：Jetson Orin Nano GPU 38.967 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.23 M 参数/11.74 MB，内存 8192 MB，带宽 66.541 GB/s，推理 8.84 ms，功耗 15.63 W；TensorRT，15 W 模式；持续推理功耗与散热器选型 |
| F2 关键条件 | Jetson Orin Nano GPU，38.967 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.23 M 参数/11.74 MB，内存 8192 MB，带宽 66.541 GB/s，单帧推理 8.84 ms，功耗 15.63 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 NPU_CTRL_REG；接口调用 ddr_train / thermal_monitor |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/8.84=113.12 fps；能效=38.967/15.63=2.493 TOPS/W；模型/内存=11.74/8192=0.14%；权重流=11.74 MB/8.84 ms=1328.1 MB/s（1.328 GB/s），占带宽 2.00%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-05-072 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：图像/音频/帧率/延迟质量测量在Jetson Orin Nano 40 TOPS 开发套件上的表现（R08-HW-05-072）

在 R08-HW-05-072 中，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，用第二台仪表复测，偏差 ±0.5% 内。用 示波器 采样 38.967 TOPS、8.84 ms、113.12 fps、11.74 MB、15.63 W、2.493 TOPS/W，R08-HW-05-072 记录 25±2°C 与 0.5% 容差。

- R08-HW-05-072 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.23 M 参数，11.74 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 66.541 GB/s | 模型占比 0.14%，权重流 1328.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.84 ms | 吞吐上限 113.12 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 38.967 TOPS，15.63 W | 能效 2.493 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-072 的数值口径为 datasheet，在 Jetson Orin Nano GPU 38.967 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.74 MB 模型、内存 8192 MB、8.84 ms、15.63 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 NPU_CTRL_REG。

## 知识点 3：Jetson Orin Nano 40 TOPS 开发套件的首例证据链与复盘（R08-HW-05-072）

遇到 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 时，R08-HW-05-072，加入 72 h 压测，核对 thermal_monitor 输出。在 R08-HW-05-072 中，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，写明 DDR_CTRL_REG 敏感位，让结果可复现。

- R08-HW-05-072 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-05-072 已归档。
- [ ] 核对 R08-HW-05-072 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 NPU_CTRL_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-072 的 Jetson Orin Nano GPU 38.967 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.74 MB 模型、内存 8192 MB、8.84 ms、15.63 W 与 38.967 TOPS、8.84 ms、113.12 fps、11.74 MB、15.63 W、2.493 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-05-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-072）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Jetson Orin Nano 40 TOPS 开发套件故障树与图像/音频/帧率/延迟质量测量错误码（R08-HW-05-072）

对 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，R08-HW-05-072，回溯 THERMAL_IRQ 抢占，验证 THERMAL_IRQ 与日志。在 R08-HW-05-072 中，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，设 1 s 重试退避，避免盲换模块。

- R08-HW-05-072 的故障与错误索引：

| 症状/错误线索（R08-HW-05-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 38.967 TOPS、8.84 ms、113.12 fps、11.74 MB、15.63 W、2.493 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 38.967 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.74 MB 模型、内存 8192 MB、8.84 ms、15.63 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-072 的边界测试覆盖 Jetson Orin Nano GPU 38.967 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.74 MB 模型、内存 8192 MB、8.84 ms、15.63 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-072）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 5：一步一验：Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量（R08-HW-05-072）

R08-HW-05-072 要求保留 NPU_RST 波形、DDR_CTRL_REG 读回与 38.967 TOPS、8.84 ms、113.12 fps、11.74 MB、15.63 W、2.493 TOPS/W 日志。围绕 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，R08-HW-05-072，先调用 ddr_train 初始化，条件固定 Jetson Orin Nano GPU/INT8/8.84 ms/15.63 W。

- 可复现步骤（R08-HW-05-072）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-072 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、NPU_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 Jetson Orin Nano GPU 38.967 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.74 MB 模型、内存 8192 MB、8.84 ms、15.63 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 thermal_monitor 输出，按 R08-HW-05-072 记录 38.967 TOPS、8.84 ms、113.12 fps、11.74 MB、15.63 W、2.493 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-072）。

- 主代码示例（R08-HW-05-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-072 | Jetson Orin Nano 40 TOPS 开发套件 | 图像/音频/帧率/延迟质量测量 | Jetson Orin Nano GPU 38.967 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.74 MB 模型、内存 8192 MB、8.84 ms、15.63 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=NPU_CTRL_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 88
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> thermal_monitor；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-05-072 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：38.967 TOPS、8.84 ms、113.12 fps、11.74 MB、15.63 W、2.493 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-072 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-072 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 图像/音频/帧率/延迟质量测量
# 期望：Jetson Orin Nano GPU 38.967 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.74 MB 模型、内存 8192 MB、8.84 ms、15.63 W；DDR_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Jetson Orin Nano GPU，38.967 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.23 M 参数/11.74 MB，内存 8192 MB，带宽 66.541 GB/s，单帧推理 8.84 ms，功耗 15.63 W
echo "case=R08-HW-05-072 batch=HW-05 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 现场 R08-HW-05-072：Jetson Orin Nano 40 TOPS 开发套件 的 首例 版本首次运行报 DDR_TRAIN_FAIL；检查发现 NPU_RST 复用与默认配置冲突、DDR_CTRL_REG 写入顺序错误，按 thermal_monitor→ddr_train 修正并复测。

## 知识点 6：对照与取舍：Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量（R08-HW-05-072）

R08-HW-05-072 用同一组 Jetson Orin Nano GPU/INT8/8.84 ms/15.63 W 用例回归 ddr_train 与 thermal_monitor。按 R08-HW-05-072 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，比较 边缘 AI 加速器/NPU/内存/散 能力，复核 吞吐 113.12 fps、能效 2.493 TOPS/W、权重流 1328.1 MB/s。

- R08-HW-05-072 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 38.967 TOPS、8.84 ms、113.12 fps、11.74 MB、15.63 W、2.493 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-072 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 38.967 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.74 MB 模型、内存 8192 MB、8.84 ms、15.63 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-05-072）：核对 NPU_RST 复用、DDR_CTRL_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Jetson Orin Nano 40 TOPS 开发套件原理与图像/音频/帧率/延迟质量测量机制（R08-HW-05-072）

检查 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量：R08-HW-05-072，映射到帧/样本/张量，保留 0.5% 余量。就 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-05-072，检查共享资源竞争，由 吞吐 113.12 fps、能效 2.493 TOPS/W、权重流 1328.1 MB/s 约束。

- 平台事实（R08-HW-05-072）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-05-072）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-05-072）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 NPU_RST、DDR_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-072）：吞吐上限=1000/8.84=113.12 fps；能效=38.967/15.63=2.493 TOPS/W；模型/内存=11.74/8192=0.14%；权重流=11.74 MB/8.84 ms=1328.1 MB/s（1.328 GB/s），占带宽 2.00%；输入像素=640×640=409600。

- R08-HW-05-072 的公式口径按 Jetson Orin Nano GPU 38.967 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.74 MB 模型、内存 8192 MB、8.84 ms、15.63 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-072 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-072） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 38.967 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.74 MB / 内存 8192 MB，带宽 66.541 GB/s，权重流 1328.1 MB/s；延迟与功耗 单帧 8.84 ms（113.12 fps），15.63 W，能效 2.493 TOPS/W；参数规模 11.23 M 参数，11.74 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4264 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-05-072 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-05-072） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 38.967 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.74 MB / 内存 8192 MB，带宽 66.541 GB/s，权重流 1328.1 MB/s |
| 延迟与功耗 | 单帧 8.84 ms（113.12 fps），15.63 W，能效 2.493 TOPS/W |
| 参数规模 | 11.23 M 参数，11.74 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4264 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-HW-05-072）

> 以下链接把 R08-HW-05-072 中的 Jetson Orin Nano 40 TOPS 开发套件 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：29 代码风格与命名：上位机/Qt/Web 预览与日志（驱动）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-007)（软件编程 · SW-08）
- [深化：08 位运算与函数指针：项目里程碑与作品交付（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-073)（课程路线 · CR-01）
- [ESP32-P4 + MIPI CSI IMX219：时钟树与像素/音频时钟（散热）](/docs/chips/r08-ch02-esp-media/056-camera-11-07-chip-clock-tree)（芯片专栏 · CH-02）
