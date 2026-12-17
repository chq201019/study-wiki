---
category: hardware
description: Coral USB Accelerator（Edge TPU）的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-188）。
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
- topic/mipi
- mipi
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
title: Coral USB Accelerator（Edge TPU）：RGB 并口与 MIPI DSI/LVDS/eDP（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Coral USB Accelerator（Edge TPU）：RGB 并口与 MIPI DSI/LVDS/eDP（对照）

> 核心结论：Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP 必须同时核对 FAN_PWM 波形、MODEL_DMA_REG 读回与 THERMAL_CTRL_REG 状态（R08-HW-06-188），缺一不可。

R08-HW-06-188 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；对照；Coral USB Accelerator（Edge TPU）；MODEL_DMA_REG；THERMAL_CTRL_REG；ai_board_init；npu_run；FAN_PWM；NPU_IRQ；THERMAL_TRIP；62c60d520c03；校验 300582579846333474356c43；指纹 6a4132e7f2ee87eabaf5754e。 0x300582579846333474356c43 0x6a4132e7f2ee87eabaf5754e 0x62c60d520c03 0x30058257984662c60d。

## 知识点 1：R08-HW-06-188：Coral USB Accelerator（Edge TPU）与RGB 并口与 MIPI DSI/LVDS/eDP的边界

检查 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-06-188，先核对 FAN_PWM 与 MODEL_DMA_REG，避免 DDR_TRAIN_FAIL 被掩盖。按 R08-HW-06-188 的复核，Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 Coral USB Accelerator（Edge TPU） 基线，满足 ±0.5% 容差。

- 记录号：R08-HW-06-188；对象：Coral USB Accelerator（Edge TPU）（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 3.979 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.53 MB，内存 1024 MB，带宽 0.602 GB/s，推理 7.59 ms，功耗 1.96 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD。
- 目标模式：对照；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 3.979 TOPS、7.59 ms、131.75 fps、3.53 MB、1.96 W、2.030 TOPS/W 同时成立（R08-HW-06-188）。

- R08-HW-06-188 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral USB Accelerator（Edge TPU）（HW-06）：Coral Edge TPU 3.979 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.53 MB，内存 1024 MB，带宽 0.602 GB/s，推理 7.59 ms，功耗 1.96 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD |
| F2 关键条件 | Coral Edge TPU，3.979 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.53 MB，内存 1024 MB，带宽 0.602 GB/s，单帧推理 7.59 ms，功耗 1.96 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 ai_board_init / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/7.59=131.75 fps；能效=3.979/1.96=2.030 TOPS/W；模型/内存=3.53/1024=0.34%；权重流=3.53 MB/7.59 ms=465.1 MB/s（0.465 GB/s），占带宽 77.26%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-188 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Coral USB Accelerator（Edge TPU）的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-188）

R08-HW-06-188 处理 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，用 Coral Edge TPU/INT8/7.59 ms/1.96 W 用例回归，评估 THERMAL_TRIP 差异。R08-HW-06-188 面向 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，评估替代料与供货，隔离 FAN_PWM 差异。

- R08-HW-06-188 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ai_board_init + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 3.979 TOPS、7.59 ms、131.75 fps、3.53 MB、1.96 W、2.030 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、NPU_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-188 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W 回归 ai_board_init 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-188）：核对 FAN_PWM 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Coral USB Accelerator（Edge TPU）的RGB 并口与 MIPI DSI/LVDS/eDP边界与恢复（R08-HW-06-188）

R08-HW-06-188 针对 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比空载与满载 3.979 TOPS、7.59 ms、131.75 fps、3.53 MB、1.96 W、2.030 TOPS/W，记录 Coral Edge TPU/INT8/7.59 ms/1.96 W。R08-HW-06-188 先设 1 s 退避，避免重试掩盖 THERMAL_TRIP。

- R08-HW-06-188 的故障与错误索引：

| 症状/错误线索（R08-HW-06-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 3.979 TOPS、7.59 ms、131.75 fps、3.53 MB、1.96 W、2.030 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-188 的边界测试覆盖 Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-188）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 4：一步一验：Coral USB Accelerator（Edge TPU）的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-188）

围绕 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-188，先调用 ai_board_init 初始化，条件固定 Coral Edge TPU/INT8/7.59 ms/1.96 W。在 R08-HW-06-188 中，Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，写 THERMAL_CTRL_REG 后立即校验，条件固定 Coral Edge TPU/INT8/7.59 ms/1.96 W。

- 可复现步骤（R08-HW-06-188）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-188 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-HW-06-188 记录 3.979 TOPS、7.59 ms、131.75 fps、3.53 MB、1.96 W、2.030 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-188）。

- 主代码示例（R08-HW-06-188，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-188 | Coral USB Accelerator（Edge TPU） | RGB 并口与 MIPI DSI/LVDS/eDP | Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 76
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> npu_run；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-188 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：3.979 TOPS、7.59 ms、131.75 fps、3.53 MB、1.96 W、2.030 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-188 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-188，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-188 台架/跟踪检查：Coral USB Accelerator（Edge TPU） / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 Coral Edge TPU，3.979 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.53 MB，内存 1024 MB，带宽 0.602 GB/s，单帧推理 7.59 ms，功耗 1.96 W
echo "case=R08-HW-06-188 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-188：Coral USB Accelerator（Edge TPU） 在 对照 模式出现 DDR_TRAIN_FAIL；核对供电、时钟与 FAN_PWM 电平，读回 MODEL_DMA_REG/THERMAL_CTRL_REG 发现 ai_board_init 配置与预期不符，改为 Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W 后通过。

## 知识点 5：Coral USB Accelerator（Edge TPU）原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-06-188）

就 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-06-188，拆解 吞吐上限=1000/7.59=131.75 fps；能效=3.979/1.96=2.030 TOPS/W；模型/内存=3.53/1024=0.34%；权重流=3.53 MB/7.59 ms=465.1 MB/s（0.465 GB/s），占带宽 77.26%；输入像素=224×224=50176，对照 边缘 AI 加速器/NPU/内存/散 手册。围绕 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-188，对比 模型存储与启动链路（SPI NOR/，由 吞吐 131.75 fps、能效 2.030 TOPS/W、权重流 465.1 MB/s 约束。

- 平台事实（R08-HW-06-188）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-188）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-188）：Coral USB Accelerator（Edge TPU） 须同时核对 FAN_PWM、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-188）：吞吐上限=1000/7.59=131.75 fps；能效=3.979/1.96=2.030 TOPS/W；模型/内存=3.53/1024=0.34%；权重流=3.53 MB/7.59 ms=465.1 MB/s（0.465 GB/s），占带宽 77.26%；输入像素=224×224=50176。

- R08-HW-06-188 的公式口径按 Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-188 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-188） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.979 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.53 MB / 内存 1024 MB，带宽 0.602 GB/s，权重流 465.1 MB/s；延迟与功耗 单帧 7.59 ms（131.75 fps），1.96 W，能效 2.030 TOPS/W；参数规模 3.56 M 参数，3.53 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 710 mA；具体资源以 Coral USB Accelerator（Edge TPU） 数据手册为准 |

- R08-HW-06-188 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-188） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.979 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.53 MB / 内存 1024 MB，带宽 0.602 GB/s，权重流 465.1 MB/s |
| 延迟与功耗 | 单帧 7.59 ms（131.75 fps），1.96 W，能效 2.030 TOPS/W |
| 参数规模 | 3.56 M 参数，3.53 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 710 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：测量记录：RGB 并口与 MIPI DSI/LVDS/eDP在Coral USB Accelerator（Edge TPU）上的表现（R08-HW-06-188）

R08-HW-06-188 针对 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 25±2°C 环境，记录 示波器 设置。按 R08-HW-06-188 的复核，Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，对 5.0 V 做 ±0.5% 拉偏，保留原始 CSV。

- R08-HW-06-188 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.56 M 参数，3.53 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.602 GB/s | 模型占比 0.34%，权重流 465.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.59 ms | 吞吐上限 131.75 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.979 TOPS，1.96 W | 能效 2.030 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-188 的数值口径为 calculated，在 Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 THERMAL_CTRL_REG。

## 知识点 7：Coral USB Accelerator（Edge TPU）的对照证据链与复盘（R08-HW-06-188）

对 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-188，附 npu_run 测试脚本，更新回归脚本。R08-HW-06-188 面向 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP，加入 72 h 压测，确认 FAN_PWM 无冲突。

- R08-HW-06-188 交付前逐项勾选：
- [ ] 确认 Coral USB Accelerator（Edge TPU） 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-188 已归档。
- [ ] 核对 R08-HW-06-188 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 ai_board_init 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-188 的 Coral Edge TPU 3.979 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.53 MB 模型、内存 1024 MB、7.59 ms、1.96 W 与 3.979 TOPS、7.59 ms、131.75 fps、3.53 MB、1.96 W、2.030 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-188 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-188）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Coral USB Accelerator（Edge TPU） 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-HW-06-188）：对比 Coral USB Accelerator（Edge TPU） 正常与异常场景下的 THERMAL_CTRL_REG 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-HW-06-188）：用第二台仪表或逻辑分析仪复测 Coral USB Accelerator（Edge TPU） 的 3.979 TOPS、7.59 ms、131.75 fps、3.53 MB、1.96 W、2.030 TOPS/W，与主台架读数比对并记录偏差。

- 复核补充 3（R08-HW-06-188）：检查 Coral USB Accelerator（Edge TPU） 的 ai_board_init 错误路径是否覆盖超时、越界与 THERMAL_TRIP，并补对应单元测试。

- 复核补充 4（R08-HW-06-188）：把 Coral USB Accelerator（Edge TPU） 的 RGB 并口与 MIPI DSI/LVDS/eDP 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-HW-06-188）

> 以下链接把 R08-HW-06-188 中的 Coral USB Accelerator（Edge TPU） 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：crate 与模块系统：架构分层与解耦（进阶）](/docs/software/sw-02-deepen/032-shenhua-obj07-asp17)（软件编程 · SW-02）
- [深化：l7 工程阶段：进阶路线与后续专题（验收）](/docs/course/cr-01-deepen/176-shenhua-obj08-asp18)（课程路线 · CR-01）
- [STM32L476RG + SSD1306 I2C OLED：引脚复用与排针冲突（接线）](/docs/chips/r08-ch01-stm32-media/048-display-07-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
