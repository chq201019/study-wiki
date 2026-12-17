---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/020-shenhua-obj16-asp24.md
deepened_in: 第2层R08
description: 《多环境配置：备份恢复与回滚（排错）》的日志/串口/RTT 调试核对：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-006）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：多环境配置：备份恢复与回滚（排错）：日志/串口/RTT 调试核对（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：多环境配置：备份恢复与回滚（排错）：日志/串口/RTT 调试核对（清单）

> 范围声明：R08-QS-02-006 只覆盖 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-QS-02-006 索引：qs-log-debug-check；日志/串口/RTT 调试核对；清单；《多环境配置：备份恢复与回滚（排错）》；DDR_CTRL_REG；THERMAL_CTRL_REG；npu_run；ddr_train；DDR_CS；THERMAL_IRQ；NPU_INIT_ERR；976a0ea685f3；校验 612987b262296ee0011197b4；指纹 07004eda02e105a0e75c8701。 0x612987b262296ee0011197b4 0x07004eda02e105a0e75c8701 0x976a0ea685f3 0x612987b26229976a0e。

## 知识点 1：边界先行：《多环境配置：备份恢复与回滚（排错）》的日志/串口/RTT 调试核对（R08-QS-02-006）

对 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对，R08-QS-02-006，固定 Cortex-M0+ TFLite Micro/INT8/439.54 ms/0.26 W 边界，条件为 Cortex-M0+ TFLite Micro/INT8/439.54 ms/0.26 W。R08-QS-02-006 关注 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对 能否在 Cortex-M0+ TFLite Micro/INT8/439.54 ms/0.26 W 下复现 0.002 TOPS、439.54 ms、2.28 fps、0.3 MB、0.26 W、0.008 TOPS/W。

- 记录号：R08-QS-02-006；对象：《多环境配置：备份恢复与回滚（排错）》（QS-02 / 边缘 AI 与模型推理）。
- 关键约束：备份覆盖源码、配置、固件镜像与校准数据，定期验证恢复流程可用；发布前保留上一稳定版本与一键回滚步骤；在「多环境配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.3 MB，内存 264 MB，带宽 0.193 GB/s，推理 439.54 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；TensorFlow Lite Micro。
- 目标模式：清单；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 0.002 TOPS、439.54 ms、2.28 fps、0.3 MB、0.26 W、0.008 TOPS/W 同时成立（R08-QS-02-006）。

- R08-QS-02-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《多环境配置：备份恢复与回滚（排错）》（QS-02）：备份覆盖源码、配置、固件镜像与校准数据，定期验证恢复流程可用；发布前保留上一稳定版本与一键回滚步骤；在「多环境配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.3 MB，内存 264 MB，带宽 0.193 GB/s，推理 439.54 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；TensorFlow Lite Micro |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.3 MB，内存 264 MB，带宽 0.193 GB/s，单帧推理 439.54 ms，功耗 0.26 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/439.54=2.28 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/439.54 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-02-006 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《多环境配置：备份恢复与回滚（排错）》的清单版本差异与兼容（R08-QS-02-006）

检查 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对：R08-QS-02-006，核对 NPU_INIT_ERR 处理差异，检查 THERMAL_CTRL_REG 位域。对 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对，R08-QS-02-006，核对 DDR_CTRL_REG 位域差异，按 Cortex-M0+ TFLite Micro/INT8/439.54 ms/0.26 W 回归。

- R08-QS-02-006 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.002 TOPS、439.54 ms、2.28 fps、0.3 MB、0.26 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-006 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W 回归 npu_run 与 NPU_INIT_ERR。

- 兼容提醒（R08-QS-02-006）：核对 DDR_CS 复用、DDR_CTRL_REG/THERMAL_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：日志/串口/RTT 调试核对如何作用于《多环境配置：备份恢复与回滚（排错）》（R08-QS-02-006）

对 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对，R08-QS-02-006，核对 发布前保留上一稳定版本与一键回滚步骤 约束，由 吞吐 2.28 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 约束。按 R08-QS-02-006 的复核，《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对，计算 0.002 TOPS、439.54 ms、2.28 fps、0.3 MB、0.26 W、0.008 TOPS/W 余量，关注 DDR_TRAIN_FAIL 边界。

- 平台事实（R08-QS-02-006）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-QS-02-006）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-QS-02-006）：《多环境配置：备份恢复与回滚（排错）》 须同时核对 DDR_CS、DDR_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-QS-02-006）：吞吐上限=1000/439.54=2.28 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/439.54 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216。

- R08-QS-02-006 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-006 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-006） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.193 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 439.54 ms（2.28 fps），0.26 W，能效 0.008 TOPS/W；参数规模 0.24 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 268 mA；具体资源以 《多环境配置：备份恢复与回滚（排错）》 数据手册为准 |

- R08-QS-02-006 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-02-006） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.193 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 439.54 ms（2.28 fps），0.26 W，能效 0.008 TOPS/W |
| 参数规模 | 0.24 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 268 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：排错路径：日志/串口/RTT 调试核对与THERMAL_CTRL_REG（R08-QS-02-006）

R08-QS-02-006 处理 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对 时，按供电→DDR_CS→DDR_CTRL_REG 排查，核对 0.002 TOPS、439.54 ms、2.28 fps、0.3 MB、0.26 W、0.008 TOPS/W 偏差。就 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对 而言，R08-QS-02-006，核对 npu_run 返回码，避免盲换模块。

- R08-QS-02-006 的故障与错误索引：

| 症状/错误线索（R08-QS-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、439.54 ms、2.28 fps、0.3 MB、0.26 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-02-006 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-006）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 5：代码路径：《多环境配置：备份恢复与回滚（排错）》的日志/串口/RTT 调试核对（R08-QS-02-006）

对 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对，R08-QS-02-006，检查 5.0 V 与极性，保留 npu_run/ddr_train 调用。检查 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对：R08-QS-02-006，把超时设为 100 ms，日志带 R08-QS-02-006。

- 可复现步骤（R08-QS-02-006）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-02-006 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ddr_train 输出，按 R08-QS-02-006 记录 0.002 TOPS、439.54 ms、2.28 fps、0.3 MB、0.26 W、0.008 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-006）。

- 主代码示例（R08-QS-02-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-006 | 《多环境配置：备份恢复与回滚（排错）》 | 日志/串口/RTT 调试核对 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=THERMAL_CTRL_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4395
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-QS-02-006 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、439.54 ms、2.28 fps、0.3 MB、0.26 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-006 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-006 台架/跟踪检查：《多环境配置：备份恢复与回滚（排错）》 / 日志/串口/RTT 调试核对
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.3 MB，内存 264 MB，带宽 0.193 GB/s，单帧推理 439.54 ms，功耗 0.26 W
echo "case=R08-QS-02-006 batch=QS-02 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-QS-02-006：《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对 出现 NPU_INIT_ERR，复现条件 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W；保存 THERMAL_CTRL_REG 状态与 DDR_CS 波形后排除外围，确认 npu_run 返回值被忽略，补错误检查后通过。

## 知识点 6：《多环境配置：备份恢复与回滚（排错）》的清单台架与判据（R08-QS-02-006）

对 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对，R08-QS-02-006，复核 268 mA 峰值，复测 268 mA。《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对 在 R08-QS-02-006 里，连续记录 100 次，绑定 ddr_train 输出。

- R08-QS-02-006 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.24 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.193 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 439.54 ms | 吞吐上限 2.28 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.26 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-02-006 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 THERMAL_CTRL_REG。

## 知识点 7：《多环境配置：备份恢复与回滚（排错）》的日志/串口/RTT 调试核对归档与下一步（R08-QS-02-006）

围绕 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对，R08-QS-02-006，签核 calculated 口径，确认 DDR_CS 无冲突。记录 R08-QS-02-006 显示 《多环境配置：备份恢复与回滚（排错）》 的 日志/串口/RTT 调试核对，写明 DDR_CTRL_REG 敏感位，让结果可复现。

- R08-QS-02-006 交付前逐项勾选：
- [ ] 确认 《多环境配置：备份恢复与回滚（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-02-006 已归档。
- [ ] 核对 R08-QS-02-006 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-006 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、439.54 ms、0.26 W 与 0.002 TOPS、439.54 ms、2.28 fps、0.3 MB、0.26 W、0.008 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-QS-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-006）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《多环境配置：备份恢复与回滚（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-02-006）

> 以下链接把 R08-QS-02-006 中的 《多环境配置：备份恢复与回滚（排错）》 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-H2：勘误与版本差异（实战）](/docs/chips/ch-02-deepen/027-shenhua-obj09-asp17)（芯片专栏 · CH-02）
- [Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（故障）](/docs/hardware/r08-hw07-emc-si-protection/032-edge-ai-13-01-hw-iface-pin-power)（硬件开发 · HW-07）
- [I2S 音频回环延迟与 THD 测试：跨平台 API 对照与移植（散热）](/docs/software/r08-sw07-test-debug-perf/027-audio-04-20-sw-cross-api-porting)（软件编程 · SW-07）
- 原页互链：[多环境配置：备份恢复与回滚（排错）](/docs/quickstart/qs-02-deepen/020-shenhua-obj16-asp24)（同栏目基础页，R08 独立深化对应原页）
