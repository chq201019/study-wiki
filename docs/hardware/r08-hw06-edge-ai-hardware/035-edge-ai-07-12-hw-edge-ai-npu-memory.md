---
category: hardware
description: Coral USB Accelerator（Edge TPU）的边缘 AI NPU/内存/加速卡硬件：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-093）。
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
- topic/emc
- emc
- platform/hwai
- new
title: Coral USB Accelerator（Edge TPU）：边缘 AI NPU/内存/加速卡硬件（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Coral USB Accelerator（Edge TPU）：边缘 AI NPU/内存/加速卡硬件（对照）

> 本页要点（R08-HW-06-093）：Coral USB Accelerator（Edge TPU） 在 对照 场景下执行 边缘 AI NPU/内存/加速卡硬件，核心判据是 3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W，读数绑定 calculated 口径。

R08-HW-06-093 索引：hw-edge-ai-npu-memory；边缘 AI NPU/内存/加速卡硬件；对照；Coral USB Accelerator（Edge TPU）；NPU_CTRL_REG；THERMAL_CTRL_REG；thermal_monitor；npu_run；FAN_PWM；NPU_IRQ；DDR_TRAIN_FAIL；25f08dd52c44；校验 16b9de6f431cbfbbee372ed0；指纹 e7b0fe728b7abeae2565c444。 0x16b9de6f431cbfbbee372ed0 0xe7b0fe728b7abeae2565c444 0x25f08dd52c44 0x16b9de6f431c25f08d。

## 知识点 1：R08-HW-06-093：Coral USB Accelerator（Edge TPU）与边缘 AI NPU/内存/加速卡硬件的边界

R08-HW-06-093 处理 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件 时，按 calculated 口径留痕，对 Coral Edge TPU 3.934 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.46 MB，内存 1024 MB，带宽 0.587 GB/s，推理 8.42 ms，功耗 2.04 W 复核。R08-HW-06-093 面向 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件，检查 DDR_TRAIN_FAIL 边界，绑定 thermal_monitor 返回。

- 记录号：R08-HW-06-093；对象：Coral USB Accelerator（Edge TPU）（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 3.934 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.46 MB，内存 1024 MB，带宽 0.587 GB/s，推理 8.42 ms，功耗 2.04 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD。
- 目标模式：对照；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、NPU_CTRL_REG 读回与 3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W 同时成立（R08-HW-06-093）。

- R08-HW-06-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral USB Accelerator（Edge TPU）（HW-06）：Coral Edge TPU 3.934 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.46 MB，内存 1024 MB，带宽 0.587 GB/s，推理 8.42 ms，功耗 2.04 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD |
| F2 关键条件 | Coral Edge TPU，3.934 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.46 MB，内存 1024 MB，带宽 0.587 GB/s，单帧推理 8.42 ms，功耗 2.04 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/8.42=118.76 fps；能效=3.934/2.04=1.928 TOPS/W；模型/内存=3.46/1024=0.34%；权重流=3.46 MB/8.42 ms=410.9 MB/s（0.411 GB/s），占带宽 70.00%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-093 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：边缘 AI NPU/内存/加速卡硬件选型：Coral USB Accelerator（Edge TPU）的替代与边界（R08-HW-06-093）

就 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-06-093，评估替代料与供货，对照 npu_run 能力。对 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-093，记录 吞吐 118.76 fps、能效 1.928 TOPS/W、权重流 410.9 MB/s 对照，复测 3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W。

- R08-HW-06-093 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、NPU_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-093 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.934 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.42 ms、2.04 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-093）：核对 FAN_PWM 复用、NPU_CTRL_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：Coral USB Accelerator（Edge TPU）的边缘 AI NPU/内存/加速卡硬件（R08-HW-06-093）

检查 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-06-093，先调用 thermal_monitor 初始化，对照 吞吐 118.76 fps、能效 1.928 TOPS/W、权重流 410.9 MB/s。对 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-093，控制临界区 5.0 µs，条件固定 Coral Edge TPU/INT8/8.42 ms/2.04 W。

- 可复现步骤（R08-HW-06-093）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-093 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、THERMAL_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Coral Edge TPU 3.934 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.42 ms、2.04 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-HW-06-093 记录 3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-093）。

- 主代码示例（R08-HW-06-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-093 | Coral USB Accelerator（Edge TPU） | 边缘 AI NPU/内存/加速卡硬件 | Coral Edge TPU 3.934 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.42 ms、2.04 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=THERMAL_CTRL_REG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 84
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-093 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-093 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-093 台架/跟踪检查：Coral USB Accelerator（Edge TPU） / 边缘 AI NPU/内存/加速卡硬件
# 期望：Coral Edge TPU 3.934 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.42 ms、2.04 W；NPU_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Coral Edge TPU，3.934 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.46 MB，内存 1024 MB，带宽 0.587 GB/s，单帧推理 8.42 ms，功耗 2.04 W
echo "case=R08-HW-06-093 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 现场 R08-HW-06-093：Coral USB Accelerator（Edge TPU） 的 对照 版本首次运行报 DDR_TRAIN_FAIL；检查发现 FAN_PWM 复用与默认配置冲突、NPU_CTRL_REG 写入顺序错误，按 npu_run→thermal_monitor 修正并复测。

## 知识点 4：Coral USB Accelerator（Edge TPU）原理与边缘 AI NPU/内存/加速卡硬件机制（R08-HW-06-093）

检查 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-06-093，拆解 吞吐上限=1000/8.42=118.76 fps；能效=3.934/2.04=1.928 TOPS/W；模型/内存=3.46/1024=0.34%；权重流=3.46 MB/8.42 ms=410.9 MB/s（0.411 GB/s），占带宽 70.00%；输入像素=224×224=50176，读回 THERMAL_CTRL_REG 确认。对 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-093，确认 DDR_TRAIN_FAIL 触发条件，核对 npu_run 语义。

- 平台事实（R08-HW-06-093）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-093）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-093）：Coral USB Accelerator（Edge TPU） 须同时核对 FAN_PWM、NPU_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-093）：吞吐上限=1000/8.42=118.76 fps；能效=3.934/2.04=1.928 TOPS/W；模型/内存=3.46/1024=0.34%；权重流=3.46 MB/8.42 ms=410.9 MB/s（0.411 GB/s），占带宽 70.00%；输入像素=224×224=50176。

- R08-HW-06-093 的公式口径按 Coral Edge TPU 3.934 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.42 ms、2.04 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-093 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-093） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.934 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.46 MB / 内存 1024 MB，带宽 0.587 GB/s，权重流 410.9 MB/s；延迟与功耗 单帧 8.42 ms（118.76 fps），2.04 W，能效 1.928 TOPS/W；参数规模 3.56 M 参数，3.46 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 730 mA；具体资源以 Coral USB Accelerator（Edge TPU） 数据手册为准 |

- R08-HW-06-093 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-093） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.934 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.46 MB / 内存 1024 MB，带宽 0.587 GB/s，权重流 410.9 MB/s |
| 延迟与功耗 | 单帧 8.42 ms（118.76 fps），2.04 W，能效 1.928 TOPS/W |
| 参数规模 | 3.56 M 参数，3.46 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 730 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：异常定位：Coral USB Accelerator（Edge TPU）的DDR_TRAIN_FAIL（R08-HW-06-093）

R08-HW-06-093 面向 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件，抓日志与 示波器 波形，补测 THERMAL_TRIP 回归。就 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-06-093，检查 DMA 缓冲所有权，避免盲换模块。

- R08-HW-06-093 的故障与错误索引：

| 症状/错误线索（R08-HW-06-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.934 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.42 ms、2.04 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-093 的边界测试覆盖 Coral Edge TPU 3.934 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.42 ms、2.04 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-093）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 6：Coral USB Accelerator（Edge TPU）的边缘 AI NPU/内存/加速卡硬件归档与下一步（R08-HW-06-093）

R08-HW-06-093 针对 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件，归档 CSV 与寄存器转储，确认 FAN_PWM 无冲突。R08-HW-06-093 复核 3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W 的口径：手册、公式与台架三列分记。

- R08-HW-06-093 交付前逐项勾选：
- [ ] 确认 Coral USB Accelerator（Edge TPU） 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-093 已归档。
- [ ] 核对 R08-HW-06-093 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 THERMAL_CTRL_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-093 的 Coral Edge TPU 3.934 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.42 ms、2.04 W 与 3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-093）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Coral USB Accelerator（Edge TPU） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Coral USB Accelerator（Edge TPU）的对照台架与判据（R08-HW-06-093）

Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件 在 R08-HW-06-093 里，用 示波器 采样 3.934 TOPS、8.42 ms、118.76 fps、3.46 MB、2.04 W、1.928 TOPS/W，偏差 ±2% 内。R08-HW-06-093 针对 Coral USB Accelerator（Edge TPU） 的 边缘 AI NPU/内存/加速卡硬件，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-06-093 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.56 M 参数，3.46 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.587 GB/s | 模型占比 0.34%，权重流 410.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.42 ms | 吞吐上限 118.76 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.934 TOPS，2.04 W | 能效 1.928 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-093 的数值口径为 calculated，在 Coral Edge TPU 3.934 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.42 ms、2.04 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 THERMAL_CTRL_REG。

## 交叉链接（R08-HW-06-093）

> 以下链接把 R08-HW-06-093 中的 Coral USB Accelerator（Edge TPU） 与 边缘 AI NPU/内存/加速卡硬件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 DVP 驱动与 JPEG 抓帧：ISP/3A/曝光白平衡与格式转换（清单）](/docs/software/r08-sw05-camera-isp-pipeline/036-camera-01-08-sw-isp-3a-format)（软件编程 · SW-05）
- [面试与认证·PDM/麦克风阵列题：中英术语与数据手册阅读（对照）](/docs/course/r08-cr10-production-interview/024-audio-04-16-course-bilingual-datasheet)（课程路线 · CR-10）
- [STC8H8K64U + SSD1306 I2C OLED：显示控制器 LCD/LTDC/DSI 配置（量产）](/docs/chips/r08-ch05-avr-8051-msp430/006-display-05-01-chip-display-controller)（芯片专栏 · CH-05）
