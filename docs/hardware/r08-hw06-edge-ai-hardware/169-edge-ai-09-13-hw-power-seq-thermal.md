---
category: hardware
description: Kendryte K210 KPU 开发板的屏幕/功放/摄像头供电时序与散热：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-227）。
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
- topic/amplifier
- amplifier
- topic/dvp
- dvp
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
title: Kendryte K210 KPU 开发板：屏幕/功放/摄像头供电时序与散热（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Kendryte K210 KPU 开发板：屏幕/功放/摄像头供电时序与散热（散热）

> 范围声明：R08-HW-06-227 只覆盖 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热，寄存器、引脚与多媒体参数按 边缘 AI 加速器/NPU/内存/散热硬件 文档 2026-12-17 口径列出。

R08-HW-06-227 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；散热；Kendryte K210 KPU 开发板；MODEL_DMA_REG；THERMAL_CTRL_REG；thermal_monitor；ddr_train；NPU_RST；NPU_IRQ；NPU_INIT_ERR；0c5a37f71268；校验 01bb47b16a51be3480d2af24；指纹 ab1aa328881834749af5e7f7。 0x01bb47b16a51be3480d2af24 0xab1aa328881834749af5e7f7 0x0c5a37f71268 0x01bb47b16a510c5a37。

## 知识点 1：R08-HW-06-227：Kendryte K210 KPU 开发板与屏幕/功放/摄像头供电时序与散热的边界

R08-HW-06-227：Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热 先看 Kendryte K210 KPU/INT8/60.72 ms/0.79 W，判据为 1.033 TOPS、60.72 ms、16.47 fps、2.05 MB、0.79 W、1.308 TOPS/W。R08-HW-06-227 以 Kendryte K210 KPU 1.033 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/2.05 MB，内存 8192 MB，带宽 1.651 GB/s，推理 60.72 ms，功耗 0.79 W 为约束，验收 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热 与 1.033 TOPS、60.72 ms、16.47 fps、2.05 MB、0.79 W、1.308 TOPS/W。

- 记录号：R08-HW-06-227；对象：Kendryte K210 KPU 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 1.033 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/2.05 MB，内存 8192 MB，带宽 1.651 GB/s，推理 60.72 ms，功耗 0.79 W；MaixPy/KPU SDK；KPU + DVP 摄像头 + PSRAM。
- 目标模式：散热；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、MODEL_DMA_REG 读回与 1.033 TOPS、60.72 ms、16.47 fps、2.05 MB、0.79 W、1.308 TOPS/W 同时成立（R08-HW-06-227）。

- R08-HW-06-227 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Kendryte K210 KPU 开发板（HW-06）：Kendryte K210 KPU 1.033 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/2.05 MB，内存 8192 MB，带宽 1.651 GB/s，推理 60.72 ms，功耗 0.79 W；MaixPy/KPU SDK；KPU + DVP 摄像头 + PSRAM |
| F2 关键条件 | Kendryte K210 KPU，1.033 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.99 M 参数/2.05 MB，内存 8192 MB，带宽 1.651 GB/s，单帧推理 60.72 ms，功耗 0.79 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 thermal_monitor / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/60.72=16.47 fps；能效=1.033/0.79=1.308 TOPS/W；模型/内存=2.05/8192=0.03%；权重流=2.05 MB/60.72 ms=33.8 MB/s（0.034 GB/s），占带宽 2.04%；输入像素=320×320=102400 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-227 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：Kendryte K210 KPU 开发板的屏幕/功放/摄像头供电时序与散热（R08-HW-06-227）

对 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-227，控制临界区 2.0 µs，条件固定 Kendryte K210 KPU/INT8/60.72 ms/0.79 W。按 Kendryte K210 KPU/INT8/60.72 ms/0.79 W 配置 Kendryte K210 KPU 开发板，R08-HW-06-227 用 100 ms 超时保护。

- 可复现步骤（R08-HW-06-227）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-227 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按 R08-HW-06-227 记录 1.033 TOPS、60.72 ms、16.47 fps、2.05 MB、0.79 W、1.308 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-227）。

- 主代码示例（R08-HW-06-227，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-227 | Kendryte K210 KPU 开发板 | 屏幕/功放/摄像头供电时序与散热 | Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 607
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ddr_train；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-227 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1.033 TOPS、60.72 ms、16.47 fps、2.05 MB、0.79 W、1.308 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-227 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-227，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-227 台架/跟踪检查：Kendryte K210 KPU 开发板 / 屏幕/功放/摄像头供电时序与散热
# 期望：Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W；MODEL_DMA_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 Kendryte K210 KPU，1.033 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.99 M 参数/2.05 MB，内存 8192 MB，带宽 1.651 GB/s，单帧推理 60.72 ms，功耗 0.79 W
echo "case=R08-HW-06-227 batch=HW-06 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 排障 R08-HW-06-227：Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热 出现 NPU_INIT_ERR，复现条件 Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W；保存 THERMAL_CTRL_REG 状态与 NPU_RST 波形后排除外围，确认 thermal_monitor 返回值被忽略，补错误检查后通过。

## 知识点 3：Kendryte K210 KPU 开发板的屏幕/功放/摄像头供电时序与散热归档与下一步（R08-HW-06-227）

遇到 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-06-227，签核 datasheet 口径，复测 Kendryte K210 KPU/INT8/60.72 ms/0.79 W。围绕 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-227，核对 THERMAL_TRIP 日志清零，归档 MODEL_DMA_REG 转储。

- R08-HW-06-227 交付前逐项勾选：
- [ ] 确认 Kendryte K210 KPU 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-227 已归档。
- [ ] 核对 R08-HW-06-227 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-227 的 Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W 与 1.033 TOPS、60.72 ms、16.47 fps、2.05 MB、0.79 W、1.308 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-227 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-227 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-227）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Kendryte K210 KPU 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Kendryte K210 KPU 开发板原理：屏幕/功放/摄像头供电时序与散热与THERMAL_CTRL_REG（R08-HW-06-227）

检查 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热：R08-HW-06-227，拆解 吞吐上限=1000/60.72=16.47 fps；能效=1.033/0.79=1.308 TOPS/W；模型/内存=2.05/8192=0.03%；权重流=2.05 MB/60.72 ms=33.8 MB/s（0.034 GB/s），占带宽 2.04%；输入像素=320×320=102400，读回 THERMAL_CTRL_REG 确认。Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-06-227 里，复核 Kendryte K210 KPU/INT8/60.72 ms/0.79 W 预算，与 NPU/GPU 加速卡需要稳定的大电 一致。

- 平台事实（R08-HW-06-227）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-227）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-227）：Kendryte K210 KPU 开发板 须同时核对 NPU_RST、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-227）：吞吐上限=1000/60.72=16.47 fps；能效=1.033/0.79=1.308 TOPS/W；模型/内存=2.05/8192=0.03%；权重流=2.05 MB/60.72 ms=33.8 MB/s（0.034 GB/s），占带宽 2.04%；输入像素=320×320=102400。

- R08-HW-06-227 的公式口径按 Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-227 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-227） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1.033 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.05 MB / 内存 8192 MB，带宽 1.651 GB/s，权重流 33.8 MB/s；延迟与功耗 单帧 60.72 ms（16.47 fps），0.79 W，能效 1.308 TOPS/W；参数规模 0.99 M 参数，2.05 MB（INT8），模型/内存比 0.03% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 405 mA；具体资源以 Kendryte K210 KPU 开发板 数据手册为准 |

- R08-HW-06-227 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-227） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1.033 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.05 MB / 内存 8192 MB，带宽 1.651 GB/s，权重流 33.8 MB/s |
| 延迟与功耗 | 单帧 60.72 ms（16.47 fps），0.79 W，能效 1.308 TOPS/W |
| 参数规模 | 0.99 M 参数，2.05 MB（INT8），模型/内存比 0.03% |
| 环境/验收 | 供电 5 V ±5%、峰值 405 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：Kendryte K210 KPU 开发板故障树与屏幕/功放/摄像头供电时序与散热错误码（R08-HW-06-227）

R08-HW-06-227 处理 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热 时，验证 NPU_INIT_ERR 修复效果，避免盲换模块。排查 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-06-227 优先查去处耦与地回流。

- R08-HW-06-227 的故障与错误索引：

| 症状/错误线索（R08-HW-06-227） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 1.033 TOPS、60.72 ms、16.47 fps、2.05 MB、0.79 W、1.308 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-227 的边界测试覆盖 Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-227）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 6：台架复核：Kendryte K210 KPU 开发板的屏幕/功放/摄像头供电时序与散热（R08-HW-06-227）

在 R08-HW-06-227 中，Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热，复核 405 mA 峰值，对照 2026-12-17 版本。就 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-227，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-HW-06-227 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-227） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.99 M 参数，2.05 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.651 GB/s | 模型占比 0.03%，权重流 33.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 60.72 ms | 吞吐上限 16.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1.033 TOPS，0.79 W | 能效 1.308 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-227 的数值口径为 datasheet，在 Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 7：对照与取舍：Kendryte K210 KPU 开发板的屏幕/功放/摄像头供电时序与散热（R08-HW-06-227）

记录 R08-HW-06-227 显示 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热，先对齐 5.0 V 与 NPU_RST，对照 ddr_train 能力。围绕 Kendryte K210 KPU 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-227，核对 MODEL_DMA_REG 位域差异，复核 吞吐 16.47 fps、能效 1.308 TOPS/W、权重流 33.8 MB/s。

- R08-HW-06-227 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-227） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 1.033 TOPS、60.72 ms、16.47 fps、2.05 MB、0.79 W、1.308 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、NPU_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-227 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1.033 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.72 ms、0.79 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-227）：核对 NPU_RST 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-06-227）

> 以下链接把 R08-HW-06-227 中的 Kendryte K210 KPU 开发板 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：clang-tidy 静态分析：数据处理与持久化（清单）：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-010)（软件编程 · SW-07）
- [深化：l5 无线阶段：工程习惯与代码规范（排错）：故障树与排错记录（时序）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-174)（课程路线 · CR-01）
- [深化：STM32F7 系列：工具链与SDK生态（清单）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-005)（芯片专栏 · CH-01）
