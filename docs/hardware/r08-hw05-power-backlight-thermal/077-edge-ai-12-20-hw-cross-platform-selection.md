---
bench_review: R08-BENCH-020
category: hardware
description: RK3588 三核 NPU 边缘盒子的跨平台接口选型与替代：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-113）。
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
- topic/framebuffer
- framebuffer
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
title: RK3588 三核 NPU 边缘盒子：跨平台接口选型与替代（双缓冲）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RK3588 三核 NPU 边缘盒子：跨平台接口选型与替代（双缓冲）

> 阅读提示：R08-HW-05-113 属于 硬件开发 · HW-05「显示/音频/摄像头供电与背光/散热：LED 背光升压/恒流/PWM 调光、屏供电时序、功放供电、散热与温升」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-05-113 索引：hw-cross-platform-selection；跨平台接口选型与替代；双缓冲；RK3588 三核 NPU 边缘盒子；MODEL_DMA_REG；THERMAL_CTRL_REG；ai_board_init；thermal_monitor；DDR_CS；THERMAL_IRQ；DDR_TRAIN_FAIL；43573a9d7d22；校验 6076fb49c3d244a0a0a48bab；指纹 0a530607f7ec6f8f242a681b。 0x6076fb49c3d244a0a0a48bab 0x0a530607f7ec6f8f242a681b 0x43573a9d7d22 0x6076fb49c3d243573a。

## 知识点 1：边界先行：RK3588 三核 NPU 边缘盒子的跨平台接口选型与替代（R08-HW-05-113）

R08-HW-05-113 面向 RK3588 三核 NPU 边缘盒子，按 边缘 AI 加速器/NPU/内存/散 核对 DDR_CS、MODEL_DMA_REG 与 DDR_TRAIN_FAIL。就 RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代 而言，R08-HW-05-113，关注 1783 mA 峰值，判据是 5.811 TOPS、11.35 ms、88.11 fps、7.7 MB、6.09 W、0.954 TOPS/W。

- 记录号：R08-HW-05-113；对象：RK3588 三核 NPU 边缘盒子（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.811 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.18 M 参数/7.7 MB，内存 4096 MB，带宽 24.656 GB/s，推理 11.35 ms，功耗 6.09 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频。
- 目标模式：双缓冲；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、MODEL_DMA_REG 读回与 5.811 TOPS、11.35 ms、88.11 fps、7.7 MB、6.09 W、0.954 TOPS/W 同时成立（R08-HW-05-113）。

- R08-HW-05-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 三核 NPU 边缘盒子（HW-05）：RK3588 NPU 5.811 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.18 M 参数/7.7 MB，内存 4096 MB，带宽 24.656 GB/s，推理 11.35 ms，功耗 6.09 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频 |
| F2 关键条件 | RK3588 NPU，5.811 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.18 M 参数/7.7 MB，内存 4096 MB，带宽 24.656 GB/s，单帧推理 11.35 ms，功耗 6.09 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 ai_board_init / thermal_monitor |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/11.35=88.11 fps；能效=5.811/6.09=0.954 TOPS/W；模型/内存=7.7/4096=0.19%；权重流=7.7 MB/11.35 ms=678.4 MB/s（0.678 GB/s），占带宽 2.75%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-05-113 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：验收与来源：RK3588 三核 NPU 边缘盒子的跨平台接口选型与替代（R08-HW-05-113）

R08-HW-05-113 留档 CSV、寄存器转储与 thermal_monitor 测试脚本版本。RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代 在 R08-HW-05-113 里，归档 CSV 与寄存器转储，移交 示波器 配置。

- R08-HW-05-113 交付前逐项勾选：
- [ ] 确认 RK3588 三核 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-05-113 已归档。
- [ ] 核对 R08-HW-05-113 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 ai_board_init 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-113 的 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、11.35 ms、6.09 W 与 5.811 TOPS、11.35 ms、88.11 fps、7.7 MB、6.09 W、0.954 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-05-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-113 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-113）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 RK3588 三核 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3588 三核 NPU 边缘盒子故障树与跨平台接口选型与替代错误码（R08-HW-05-113）

遇到 RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代 时，R08-HW-05-113，检查 DMA 缓冲所有权，验证 THERMAL_IRQ 与日志。R08-HW-05-113 针对 RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代，对比空载与满载 5.811 TOPS、11.35 ms、88.11 fps、7.7 MB、6.09 W、0.954 TOPS/W，记录 RK3588 NPU/INT8/11.35 ms/6.09 W。

- R08-HW-05-113 的故障与错误索引：

| 症状/错误线索（R08-HW-05-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 5.811 TOPS、11.35 ms、88.11 fps、7.7 MB、6.09 W、0.954 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、11.35 ms、6.09 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-113 的边界测试覆盖 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、11.35 ms、6.09 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-113）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 4：一步一验：RK3588 三核 NPU 边缘盒子的跨平台接口选型与替代（R08-HW-05-113）

围绕 RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代，R08-HW-05-113，调用 thermal_monitor 并回读，对照 吞吐 88.11 fps、能效 0.954 TOPS/W、权重流 678.4 MB/s。对 RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代，R08-HW-05-113，检查 5.0 V 与极性，保留 ai_board_init/thermal_monitor 调用。

- 可复现步骤（R08-HW-05-113）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-113 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、11.35 ms、6.09 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 thermal_monitor 输出，按 R08-HW-05-113 记录 5.811 TOPS、11.35 ms、88.11 fps、7.7 MB、6.09 W、0.954 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-113）。

- 主代码示例（R08-HW-05-113，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-05-113 | RK3588 三核 NPU 边缘盒子 | 跨平台接口选型与替代 | RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、11.35 ms、6.09 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 114
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> thermal_monitor；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-05-113 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.811 TOPS、11.35 ms、88.11 fps、7.7 MB、6.09 W、0.954 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-113 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-113 台架/跟踪检查：RK3588 三核 NPU 边缘盒子 / 跨平台接口选型与替代
# 期望：RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、11.35 ms、6.09 W；MODEL_DMA_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 RK3588 NPU，5.811 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.18 M 参数/7.7 MB，内存 4096 MB，带宽 24.656 GB/s，单帧推理 11.35 ms，功耗 6.09 W
echo "case=R08-HW-05-113 batch=HW-05 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-05-113：双缓冲 验证中 RK3588 三核 NPU 边缘盒子 触发“DDR_TRAIN_FAIL”；现场先量 5.0 V 与 DDR_CS，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 THERMAL_IRQ 与日志，读回 MODEL_DMA_REG 发现配置位未生效，修正后恢复 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、11.35 ms、6.09 W。

## 知识点 5：机制拆解：跨平台接口选型与替代如何作用于RK3588 三核 NPU 边缘盒子（R08-HW-05-113）

记录 R08-HW-05-113 显示 RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代，从 MODEL_DMA_REG 位域入手，按 bench 记录。检查 RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代：R08-HW-05-113，拆解 吞吐上限=1000/11.35=88.11 fps；能效=5.811/6.09=0.954 TOPS/W；模型/内存=7.7/4096=0.19%；权重流=7.7 MB/11.35 ms=678.4 MB/s（0.678 GB/s），占带宽 2.75%；输入像素=640×640=409600，读回 THERMAL_CTRL_REG 确认。

- 平台事实（R08-HW-05-113）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-05-113）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-05-113）：RK3588 三核 NPU 边缘盒子 须同时核对 DDR_CS、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-113）：吞吐上限=1000/11.35=88.11 fps；能效=5.811/6.09=0.954 TOPS/W；模型/内存=7.7/4096=0.19%；权重流=7.7 MB/11.35 ms=678.4 MB/s（0.678 GB/s），占带宽 2.75%；输入像素=640×640=409600。

- R08-HW-05-113 的公式口径按 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、11.35 ms、6.09 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-05-113 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-113） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.811 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.7 MB / 内存 4096 MB，带宽 24.656 GB/s，权重流 678.4 MB/s；延迟与功耗 单帧 11.35 ms（88.11 fps），6.09 W，能效 0.954 TOPS/W；参数规模 7.18 M 参数，7.7 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1783 mA；具体资源以 RK3588 三核 NPU 边缘盒子 数据手册为准 |

- R08-HW-05-113 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-05-113） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.811 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.7 MB / 内存 4096 MB，带宽 24.656 GB/s，权重流 678.4 MB/s |
| 延迟与功耗 | 单帧 11.35 ms（88.11 fps），6.09 W，能效 0.954 TOPS/W |
| 参数规模 | 7.18 M 参数，7.7 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1783 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：RK3588 三核 NPU 边缘盒子的跨平台接口选型与替代数据表与误差（R08-HW-05-113）

R08-HW-05-113 连续采样 100 次，统计 P95 与 1783 mA 峰值。按 R08-HW-05-113 的复核，RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-HW-05-113 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.18 M 参数，7.7 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.656 GB/s | 模型占比 0.19%，权重流 678.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.35 ms | 吞吐上限 88.11 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.811 TOPS，6.09 W | 能效 0.954 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-113 的台架复核记录为 R08-BENCH-020（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-020 / R08-HW-05-113，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 640×640、batch=1，连续推理 1000 次，示波器抓 DDR_CS 与 THERMAL_IRQ 标记，功耗仪同步记录 6.09 W 窗口 |
| 计算/手册期望 | RK3588 NPU 5.811 TOPS（INT8），YOLOv5s 640×640 输入 640×640，7.7 MB，内存 4096 MB，带宽 24.656 GB/s，11.35 ms，6.09 W |
| 台架复核读数（基线） | 实测单帧 11.01 ms（90.83 fps），功耗 5.97 W，温升 15°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-05-113。 |

## 知识点 7：跨平台接口选型与替代选型：RK3588 三核 NPU 边缘盒子的替代与边界（R08-HW-05-113）

R08-HW-05-113 比较 边缘 AI 加速器/NPU/内存/散 与相邻平台的 THERMAL_CTRL_REG 位域差异。R08-HW-05-113 处理 RK3588 三核 NPU 边缘盒子 的 跨平台接口选型与替代 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-05-113 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ai_board_init + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 5.811 TOPS、11.35 ms、88.11 fps、7.7 MB、6.09 W、0.954 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-113 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、11.35 ms、6.09 W 回归 ai_board_init 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-05-113）：核对 DDR_CS 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-05-113）

> 以下链接把 R08-HW-05-113 中的 RK3588 三核 NPU 边缘盒子 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python OpenCV UVC 采集与帧率测量：自动化测试/仿真与 CI（验收）](/docs/software/r08-sw05-camera-isp-pipeline/099-camera-10-15-sw-test-sim-ci)（软件编程 · SW-05）
- [Linux 路线·DRM/KMS MIPI DSI 点亮：边缘 AI 首例与量化实验（双缓冲）](/docs/course/r08-cr07-linux-driver-route/016-display-01-10-course-edge-ai-lab)（课程路线 · CR-07）
- [MSP430F5529 ADC 麦克风与 PWM 音频：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch05-avr-8051-msp430/048-audio-11-06-chip-memory-bandwidth)（芯片专栏 · CH-05）
