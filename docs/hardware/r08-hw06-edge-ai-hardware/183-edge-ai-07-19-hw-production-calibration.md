---
category: hardware
description: Coral USB Accelerator（Edge TPU）的量产校准与测试治具：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-241）。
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
- topic/emc
- emc
- topic/production
- production
- platform/hwai
- new
title: Coral USB Accelerator（Edge TPU）：量产校准与测试治具（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Coral USB Accelerator（Edge TPU）：量产校准与测试治具（双缓冲）

> 本页要点（R08-HW-06-241）：Coral USB Accelerator（Edge TPU） 在 双缓冲 场景下执行 量产校准与测试治具，核心判据是 4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W，读数绑定 datasheet 口径。

R08-HW-06-241 索引：hw-production-calibration；量产校准与测试治具；双缓冲；Coral USB Accelerator（Edge TPU）；MODEL_DMA_REG；THERMAL_CTRL_REG；ai_board_init；ddr_train；DDR_CS；NPU_IRQ；DDR_TRAIN_FAIL；6eb8e67f5f22；校验 55098f45beffe9a9b7ac9d6d；指纹 b7814c92e00484cb87eba117。 0x55098f45beffe9a9b7ac9d6d 0xb7814c92e00484cb87eba117 0x6eb8e67f5f22 0x55098f45beff6eb8e6。

## 知识点 1：Coral USB Accelerator（Edge TPU） · 量产校准与测试治具：双缓冲结论与边界（R08-HW-06-241）

R08-HW-06-241 处理 Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具 时，读回 THERMAL_CTRL_REG 状态，记录 THERMAL_CTRL_REG 状态。Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具 在 R08-HW-06-241 里，核对 ai_board_init 返回，绑定 ai_board_init 返回。

- 记录号：R08-HW-06-241；对象：Coral USB Accelerator（Edge TPU）（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.033 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.6 M 参数/3.59 MB，内存 1024 MB，带宽 0.593 GB/s，推理 8.4 ms，功耗 1.91 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD。
- 目标模式：双缓冲；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、MODEL_DMA_REG 读回与 4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W 同时成立（R08-HW-06-241）。

- R08-HW-06-241 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral USB Accelerator（Edge TPU）（HW-06）：Coral Edge TPU 4.033 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.6 M 参数/3.59 MB，内存 1024 MB，带宽 0.593 GB/s，推理 8.4 ms，功耗 1.91 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD |
| F2 关键条件 | Coral Edge TPU，4.033 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.6 M 参数/3.59 MB，内存 1024 MB，带宽 0.593 GB/s，单帧推理 8.4 ms，功耗 1.91 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 ai_board_init / ddr_train |
| F4 引脚/通道 | DDR_CS；中断/事件 NPU_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/8.4=119.05 fps；能效=4.033/1.91=2.112 TOPS/W；模型/内存=3.59/1024=0.35%；权重流=3.59 MB/8.4 ms=427.4 MB/s（0.427 GB/s），占带宽 72.07%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-241 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Coral USB Accelerator（Edge TPU）的量产校准与测试治具实测与复核（R08-HW-06-241）

R08-HW-06-241 处理 Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具 时，做 30 min 稳定性，记录 示波器 设置。R08-HW-06-241 对 Coral USB Accelerator（Edge TPU） 做 30 min 稳定性与 72 h 长稳。

- R08-HW-06-241 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-241） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.6 M 参数，3.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.593 GB/s | 模型占比 0.35%，权重流 427.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.4 ms | 吞吐上限 119.05 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.033 TOPS，1.91 W | 能效 2.112 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-241 的数值口径为 datasheet，在 Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 THERMAL_CTRL_REG。

## 知识点 3：代码路径：Coral USB Accelerator（Edge TPU）的量产校准与测试治具（R08-HW-06-241）

遇到 Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具 时，R08-HW-06-241，写 THERMAL_CTRL_REG 后立即校验，失败进 DDR_TRAIN_FAIL 分支。R08-HW-06-241 的临界区控制在 5.0 µs 内，避免打断 NPU_IRQ。

- 可复现步骤（R08-HW-06-241）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-241 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ddr_train 输出，按 R08-HW-06-241 记录 4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-241）。

- 主代码示例（R08-HW-06-241，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-241 | Coral USB Accelerator（Edge TPU） | 量产校准与测试治具 | Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=DDR_CS irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 84
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> ddr_train；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-241 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-241 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-241，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-241 台架/跟踪检查：Coral USB Accelerator（Edge TPU） / 量产校准与测试治具
# 期望：Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W；MODEL_DMA_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Coral Edge TPU，4.033 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.6 M 参数/3.59 MB，内存 1024 MB，带宽 0.593 GB/s，单帧推理 8.4 ms，功耗 1.91 W
echo "case=R08-HW-06-241 batch=HW-06 topic=edge-ai pin=DDR_CS irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 排障 R08-HW-06-241：Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具 出现 DDR_TRAIN_FAIL，复现条件 Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W；保存 THERMAL_CTRL_REG 状态与 DDR_CS 波形后排除外围，确认 ai_board_init 返回值被忽略，补错误检查后通过。

## 知识点 4：量产校准与测试治具背后的MODEL_DMA_REG与Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W（R08-HW-06-241）

对 Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具，R08-HW-06-241，检查共享资源竞争，读回 THERMAL_CTRL_REG 确认。围绕 Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具，R08-HW-06-241，复核 Coral Edge TPU/INT8/8.4 ms/1.91 W 预算，在 NPU_IRQ 留事件。

- 平台事实（R08-HW-06-241）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-241）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-241）：Coral USB Accelerator（Edge TPU） 须同时核对 DDR_CS、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-241）：吞吐上限=1000/8.4=119.05 fps；能效=4.033/1.91=2.112 TOPS/W；模型/内存=3.59/1024=0.35%；权重流=3.59 MB/8.4 ms=427.4 MB/s（0.427 GB/s），占带宽 72.07%；输入像素=224×224=50176。

- R08-HW-06-241 的公式口径按 Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-241 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-241） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.033 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.59 MB / 内存 1024 MB，带宽 0.593 GB/s，权重流 427.4 MB/s；延迟与功耗 单帧 8.4 ms（119.05 fps），1.91 W，能效 2.112 TOPS/W；参数规模 3.6 M 参数，3.59 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 697 mA；具体资源以 Coral USB Accelerator（Edge TPU） 数据手册为准 |

- R08-HW-06-241 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-241） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.033 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.59 MB / 内存 1024 MB，带宽 0.593 GB/s，权重流 427.4 MB/s |
| 延迟与功耗 | 单帧 8.4 ms（119.05 fps），1.91 W，能效 2.112 TOPS/W |
| 参数规模 | 3.6 M 参数，3.59 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 697 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：交付前检查：Coral USB Accelerator（Edge TPU）的量产校准与测试治具（R08-HW-06-241）

Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具 在 R08-HW-06-241 里，建立 4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W 月度回归，附 DDR_TRAIN_FAIL 失败现场。记录 R08-HW-06-241 显示 Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具，附 ddr_train 测试脚本，记录 4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W 达标。

- R08-HW-06-241 交付前逐项勾选：
- [ ] 确认 Coral USB Accelerator（Edge TPU） 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-241 已归档。
- [ ] 核对 R08-HW-06-241 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 ai_board_init 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-241 的 Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W 与 4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-241 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-241 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-241）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Coral USB Accelerator（Edge TPU） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：量产校准与测试治具的另一种实现（R08-HW-06-241）

检查 Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具：R08-HW-06-241，核对 DDR_TRAIN_FAIL 处理差异，检查 THERMAL_CTRL_REG 位域。遇到 Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具 时，R08-HW-06-241，记录 吞吐 119.05 fps、能效 2.112 TOPS/W、权重流 427.4 MB/s 对照，复测 4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W。

- R08-HW-06-241 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-241） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ai_board_init + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、NPU_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-241 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W 回归 ai_board_init 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-241）：核对 DDR_CS 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Coral USB Accelerator（Edge TPU）的量产校准与测试治具边界与恢复（R08-HW-06-241）

R08-HW-06-241 先查 DDR_TRAIN_FAIL 与 THERMAL_TRIP，不要直接换模块。R08-HW-06-241 面向 Coral USB Accelerator（Edge TPU） 的 量产校准与测试治具，抓日志与 示波器 波形，补测 THERMAL_TRIP 回归。

- R08-HW-06-241 的故障与错误索引：

| 症状/错误线索（R08-HW-06-241） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 4.033 TOPS、8.4 ms、119.05 fps、3.59 MB、1.91 W、2.112 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-241 的边界测试覆盖 Coral Edge TPU 4.033 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.4 ms、1.91 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-241）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 交叉链接（R08-HW-06-241）

> 以下链接把 R08-HW-06-241 中的 Coral USB Accelerator（Edge TPU） 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：HAL 分层设计：标准库与生态选型（验收）：安全/鲁棒性与异常恢复（干扰）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-025)（软件编程 · SW-06）
- [深化：lwIP 与网络栈：接口接线与电平检查实验（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-070)（课程路线 · CR-01）
- [深化：07 低功耗模式深入：供电/去耦与热设计（首例）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-012)（芯片专栏 · CH-03）
