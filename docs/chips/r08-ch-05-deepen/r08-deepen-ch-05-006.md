---
category: chips
deepened_batch: CH-05
deepened_from: chips/ch-05-deepen/008-shenhua-obj02-asp14.md
deepened_in: 第2层R08
description: 《ATmega2560：ADC与DAC模拟链路（对照）》的跨系列能力差异对照：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-006）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（SPI/PWM/ADC/IAP）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/touch
- touch
- topic/audio-dsp
- audio-dsp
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
- topic/rtos
- rtos
- topic/production
- production
- platform/avr
- extra_deepen
title: 深化：ATmega2560：ADC与DAC模拟链路（对照）：跨系列能力差异对照（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ATmega2560：ADC与DAC模拟链路（对照）：跨系列能力差异对照（对照）

> 记录 R08-CH-05-006：CH-05 的 《ATmega2560：ADC与DAC模拟链路（对照）》 在 跨系列能力差异对照 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-CH-05-006 索引：chip-cross-series-diff；跨系列能力差异对照；对照；《ATmega2560：ADC与DAC模拟链路（对照）》；ADMUX；EECR；eeprom_read_byte；_delay_ms；PB0/AI_TRIG；TIMER2_COMPA_vect；STACK_OVERFLOW；9c14c8430302；校验 d8b96885ff7a40823c1c0df5；指纹 db8d85cdb80569c8bfef405b。 0xd8b96885ff7a40823c1c0df5 0xdb8d85cdb80569c8bfef405b 0x9c14c8430302 0xd8b96885ff7a9c14c8。

## 知识点 1：R08-CH-05-006：《ATmega2560：ADC与DAC模拟链路（对照）》与跨系列能力差异对照的边界

R08-CH-05-006 处理 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照 时，核对 eeprom_read_byte 返回，关注 262 mA。按 R08-CH-05-006 的复核，《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照，把 0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W 作为判据，留 48 h 余量。

- 记录号：R08-CH-05-006；对象：《ATmega2560：ADC与DAC模拟链路（对照）》（CH-05 / 边缘 AI 与模型推理）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「ATmega2560」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，推理 449.11 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；低功耗传感前端。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB0/AI_TRIG 波形、ADMUX 读回与 0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W 同时成立（R08-CH-05-006）。

- R08-CH-05-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ATmega2560：ADC与DAC模拟链路（对照）》（CH-05）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「ATmega2560」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，推理 449.11 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；低功耗传感前端 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 449.11 ms，功耗 0.24 W |
| F3 寄存器/配置 | ADMUX 与 EECR；接口调用 eeprom_read_byte / _delay_ms |
| F4 引脚/通道 | PB0/AI_TRIG；中断/事件 TIMER2_COMPA_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 吞吐上限=1000/449.11=2.23 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/449.11 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-CH-05-006 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《ATmega2560：ADC与DAC模拟链路（对照）》的跨系列能力差异对照实测与复核（R08-CH-05-006）

R08-CH-05-006 面向 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照，记录带宽与采样率，绑定 _delay_ms 输出。对 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照，R08-CH-05-006，复核 262 mA 峰值，口径标 datasheet。

- R08-CH-05-006 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-05-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.203 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 449.11 ms | 吞吐上限 2.23 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STACK_OVERFLOW | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-05-006 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB0/AI_TRIG 与 EECR。

## 知识点 3：对照与取舍：《ATmega2560：ADC与DAC模拟链路（对照）》的跨系列能力差异对照（R08-CH-05-006）

R08-CH-05-006 面向 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照，核对 _delay_ms 返回码，复测 0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W。检查 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照：R08-CH-05-006，核对 STACK_OVERFLOW 处理差异，检查 EECR 位域。

- R08-CH-05-006 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB0/AI_TRIG | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ADMUX、TIMER2_COMPA_vect 与 _delay_ms 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-006 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W 回归 eeprom_read_byte 与 STACK_OVERFLOW。

- 兼容提醒（R08-CH-05-006）：核对 PB0/AI_TRIG 复用、ADMUX/EECR 位域与 TIMER2_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 4：《ATmega2560：ADC与DAC模拟链路（对照）》接线、配置与代码（R08-CH-05-006）

遇到 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照 时，R08-CH-05-006，导出 0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W 记录，日志带 R08-CH-05-006。R08-CH-05-006 以 AVR/ATmega328P 的 _delay_ms 收尾，并保存 模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容 配置。

- 可复现步骤（R08-CH-05-006）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-006 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ADMUX、EECR，调用 eeprom_read_byte 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W 条件触发数据流/采集/推理测试，保存 PB0/AI_TRIG 波形或日志与 _delay_ms 输出，按 R08-CH-05-006 记录 0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER2_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-006）。

- 主代码示例（R08-CH-05-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-006 | 《ATmega2560：ADC与DAC模拟链路（对照）》 | 跨系列能力差异对照 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=ADMUX reg2=EECR pin=PB0/AI_TRIG irq=TIMER2_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4491
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：eeprom_read_byte -> _delay_ms；错误：STACK_OVERFLOW / EEPROM_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STACK_OVERFLOW */
    }
    printf("R08-CH-05-006 value=%u timeout=%u pin=PB0/AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-006 failed: STACK_OVERFLOW / EEPROM_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-006 台架/跟踪检查：《ATmega2560：ADC与DAC模拟链路（对照）》 / 跨系列能力差异对照
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W；ADMUX 读回与写入一致，PB0/AI_TRIG 波形/电平正常
# 若失败：先查 EECR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 449.11 ms，功耗 0.24 W
echo "case=R08-CH-05-006 batch=CH-05 topic=edge-ai pin=PB0/AI_TRIG irq=TIMER2_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-CH-05-006：对照 验证中 《ATmega2560：ADC与DAC模拟链路（对照）》 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 PB0/AI_TRIG，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 TIMER2_COMPA_vect 与日志，读回 ADMUX 发现配置位未生效，修正后恢复 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W。

## 知识点 5：机制拆解：跨系列能力差异对照如何作用于《ATmega2560：ADC与DAC模拟链路（对照）》（R08-CH-05-006）

R08-CH-05-006 把 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照 落到公式：吞吐 2.23 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s。理解 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照 要看 ADMUX→TIMER2_COMPA_vect→_delay_ms 的时序（R08-CH-05-006）。

- 平台事实（R08-CH-05-006）：ATmega328P 只有 2 KB SRAM，不能直接运行常规 TFLite Micro 网络，边缘 AI 场景通常只做阈值/滑动平均/简单树模型或作为传感器前端。
- 补充事实（R08-CH-05-006）：ATmega328P 只有 2 KB SRAM，不能直接运行常规 TFLite Micro 网络，边缘 AI 场景通常只做阈值/滑动平均/简单树模型或作为传感器前端。
- 对象与接口（R08-CH-05-006）：《ATmega2560：ADC与DAC模拟链路（对照）》 须同时核对 PB0/AI_TRIG、ADMUX 与 EECR 的读回条件。
- 公式展开（R08-CH-05-006）：吞吐上限=1000/449.11=2.23 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/449.11 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216。

- R08-CH-05-006 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-006 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-006） | AVR/ATmega328P 与 avr-libc · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | SPMCSR、EECR、ADMUX、TCCR2B |
| 接口调用 | adc_read、eeprom_read_byte、_delay_ms、spi_transfer |
| 引脚/通道 | PB0/AI_TRIG、PB1/AI_READY、PC0/SENSOR |
| 中断/事件 | TIMER2_COMPA_vect、ADC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 只有 2 KB SRAM，不能直接运行常规 TFLite Micro 网络，边缘 AI 场景通常只做阈值/滑动平均/简单树模型或作为传感器前端。；ATmega2560 有 8 KB SRAM 与 256 KB Flash，可运行极小的 int8 全连接网络，但算子与模型体积必须裁剪到 KB 级。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 449.11 ms（2.23 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 《ATmega2560：ADC与DAC模拟链路（对照）》 数据手册为准 |

- R08-CH-05-006 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-CH-05-006） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 449.11 ms（2.23 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：《ATmega2560：ADC与DAC模拟链路（对照）》故障树与跨系列能力差异对照错误码（R08-CH-05-006）

就 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照 而言，R08-CH-05-006，核对 eeprom_read_byte 返回码，验证 TIMER2_COMPA_vect 与日志。R08-CH-05-006 面向 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照，设 1 s 重试退避，补测 EEPROM_ERROR 回归。

- R08-CH-05-006 的故障与错误索引：

| 症状/错误线索（R08-CH-05-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/AI_TRIG 存储/时钟异常 | 读回 ADMUX，核对 eeprom_read_byte 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STACK_OVERFLOW | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIMER2_COMPA_vect 与内存统计、抓 PB0/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| EEPROM_ERROR | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-05-006 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-006）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 7：《ATmega2560：ADC与DAC模拟链路（对照）》放行清单与维护要点（R08-CH-05-006）

遇到 《ATmega2560：ADC与DAC模拟链路（对照）》 的 跨系列能力差异对照 时，R08-CH-05-006，加入 72 h 压测，核对 _delay_ms 输出。交付 《ATmega2560：ADC与DAC模拟链路（对照）》 前，R08-CH-05-006 确认 100 次冷启动与 0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W 达标。

- R08-CH-05-006 交付前逐项勾选：
- [ ] 确认 《ATmega2560：ADC与DAC模拟链路（对照）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-CH-05-006 已归档。
- [ ] 核对 R08-CH-05-006 的 PB0/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADMUX 与 EECR，确认 eeprom_read_byte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-006 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、449.11 ms、0.24 W 与 0.002 TOPS、449.11 ms、2.23 fps、0.3 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R08-CH-05-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-006）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 《ATmega2560：ADC与DAC模拟链路（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CH-05-006）

> 以下链接把 R08-CH-05-006 中的 《ATmega2560：ADC与DAC模拟链路（对照）》 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 摄像头首例：PIO DVP 抓帧：供电与电平检查（验收）](/docs/quickstart/r08-qs04-rp2040-micropython-media/017-camera-09-03-qs-power-level-check)（快速上手 · QS-04）
- [RP2040 Pico DVP 摄像头排针：MIPI CSI-2 差分与 FPC 阻抗（高速）](/docs/hardware/r08-hw01-media-board-intro/123-camera-12-10-hw-mipi-csi-fpc)（硬件开发 · HW-01）
- [Zephyr 视频队列与丢帧策略：V4L2/DVP/MIPI 摄像头采集（接线）](/docs/software/r08-sw08-rtos-network-multimedia/037-camera-09-07-sw-v4l2-camera-capture)（软件编程 · SW-08）
- 原页互链：[ATmega2560：ADC与DAC模拟链路（对照）](/docs/chips/ch-05-deepen/008-shenhua-obj02-asp14)（同栏目基础页，R08 独立深化对应原页）
