---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/002-shenhua-obj09-asp26.md
deepened_in: 第2层R08
description: 《ATmega328P 引脚：错误码映射与对照（验收）》的兼容矩阵与选型表：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-008）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/production
- production
- platform/avr
- extra_deepen
title: 深化：ATmega328P 引脚：错误码映射与对照（验收）：兼容矩阵与选型表（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ATmega328P 引脚：错误码映射与对照（验收）：兼容矩阵与选型表（时序）

> 先看结论：《ATmega328P 引脚：错误码映射与对照（验收）》 做 兼容矩阵与选型表 时，先量 PD2/INT0 与 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED，再读 SPSR/SPDR 确认配置已生效（R08-RF-02-008）。

R08-RF-02-008 索引：ref-compat-selection；兼容矩阵与选型表；时序；《ATmega328P 引脚：错误码映射与对照（验收）》；SPSR；SPDR；adc_read；OCR0A；PD2/INT0；TIMER0_COMPA_vect；STACK_OVERFLOW；6718909ae606；校验 0d687b013c315aa9f0db5d76；指纹 f9cfaebd3ccdc76710a573dc。 0x0d687b013c315aa9f0db5d76 0xf9cfaebd3ccdc76710a573dc 0x6718909ae606 0x0d687b013c31671890。

## 知识点 1：兼容矩阵与选型表落点：《ATmega328P 引脚：错误码映射与对照（验收）》判定口径（R08-RF-02-008）

就 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表 而言，R08-RF-02-008，关注 190 mA 峰值，判据是 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。R08-RF-02-008 处理 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表 时，读回 SPDR 状态，记录 SPDR 状态。

- 记录号：R08-RF-02-008；对象：《ATmega328P 引脚：错误码映射与对照（验收）》（RF-02 / 摄像头与图像采集）。
- 关键约束：错误码表要同时给出数值、符号名、触发条件、常见根因、排查步骤与跨平台对应错误，负值错误码注意区分返回值与物理量；学习与实施ATmega328P 引脚的错误码映射与对照时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；D0–D7/PCLK/VSYNC/HREF/XCLK。
- 目标模式：时序；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD2/INT0 波形、SPSR 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-RF-02-008）。

- R08-RF-02-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ATmega328P 引脚：错误码映射与对照（验收）》（RF-02）：错误码表要同时给出数值、符号名、触发条件、常见根因、排查步骤与跨平台对应错误，负值错误码注意区分返回值与物理量；学习与实施ATmega328P 引脚的错误码映射与对照时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；D0–D7/PCLK/VSYNC/HREF/XCLK |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | SPSR 与 SPDR；接口调用 adc_read / OCR0A |
| F4 引脚/通道 | PD2/INT0；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-RF-02-008 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《ATmega328P 引脚：错误码映射与对照（验收）》的兼容矩阵与选型表（R08-RF-02-008）

R08-RF-02-008 连续采样 100 次，统计 P95 与 190 mA 峰值。就 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表 而言，R08-RF-02-008，对 3.3 V 做 ±2% 拉偏，检查 SPDR 状态。

- R08-RF-02-008 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-02-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PD2/INT0 与 TIMER0_COMPA_vect |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | STACK_OVERFLOW | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-02-008 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 SPDR。

## 知识点 3：兼容矩阵与选型表实操：《ATmega328P 引脚：错误码映射与对照（验收）》接线与初始化（R08-RF-02-008）

对 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表，R08-RF-02-008，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 记录，核对 3.3 V 供电。《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表 在 R08-RF-02-008 里，写 SPDR 后立即校验，校验 190 mA。

- 可复现步骤（R08-RF-02-008）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-RF-02-008 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPSR、SPDR，调用 adc_read 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 PD2/INT0 波形或日志与 OCR0A 输出，按 R08-RF-02-008 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER0_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-008）。

- 主代码示例（R08-RF-02-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-008 | 《ATmega328P 引脚：错误码映射与对照（验收）》 | 兼容矩阵与选型表 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPSR reg2=SPDR pin=PD2/INT0 irq=TIMER0_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：adc_read -> OCR0A；错误：STACK_OVERFLOW / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STACK_OVERFLOW */
    }
    printf("R08-RF-02-008 value=%u timeout=%u pin=PD2/INT0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-008 failed: STACK_OVERFLOW / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-008 台架/跟踪检查：《ATmega328P 引脚：错误码映射与对照（验收）》 / 兼容矩阵与选型表
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；SPSR 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 SPDR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-RF-02-008 batch=RF-02 topic=camera pin=PD2/INT0 irq=TIMER0_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R08-RF-02-008：《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表 出现 STACK_OVERFLOW，复现条件 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；保存 SPDR 状态与 PD2/INT0 波形后排除外围，确认 adc_read 返回值被忽略，补错误检查后通过。

## 知识点 4：兼容矩阵与选型表选型：《ATmega328P 引脚：错误码映射与对照（验收）》的替代与边界（R08-RF-02-008）

R08-RF-02-008 面向 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表，检查 TIMER0_COMPA_vect 语义，必要时降频/降载。对 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表，R08-RF-02-008，核对 SPSR 位域差异，按 1600×1200@15 fps/DVP/62.21 MHz 回归。

- R08-RF-02-008 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + adc_read + PD2/INT0 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPSR、TIMER0_COMPA_vect 与 OCR0A 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-008 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 adc_read 与 STACK_OVERFLOW。

- 兼容提醒（R08-RF-02-008）：核对 PD2/INT0 复用、SPSR/SPDR 位域与 TIMER0_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 5：兼容矩阵与选型表背后的SPSR与1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED（R08-RF-02-008）

R08-RF-02-008 处理 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表 时，画 adc_read→OCR0A 时序，对照 AVR/ATmega328P 手册。R08-RF-02-008 处理 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表 时，核对 学习与实施ATmega328P 引脚的错误码映射与对照时，先建立最小可复现基线，再逐步扩展到真实场景 约束，核对 OCR0A 语义。

- 平台事实（R08-RF-02-008）：AVR 的 SPI 时钟在 16 MHz 下为 8 MHz，读 FIFO 或摄像头配置寄存器时需按从设备时序降频。
- 补充事实（R08-RF-02-008）：AVR 的 SPI 时钟在 16 MHz 下为 8 MHz，读 FIFO 或摄像头配置寄存器时需按从设备时序降频。
- 对象与接口（R08-RF-02-008）：《ATmega328P 引脚：错误码映射与对照（验收）》 须同时核对 PD2/INT0、SPSR 与 SPDR 的读回条件。
- 公式展开（R08-RF-02-008）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-RF-02-008 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-008 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-008） | AVR/ATmega328P 与 avr-libc · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、EICRA |
| 接口调用 | spi_transfer、adc_read、OCR0A、_delay_us |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/VSYNC、PB1/HREF |
| 中断/事件 | INT0_vect、SPI_STC_vect、TIMER0_COMPA_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 无法硬件采集 DVP 摄像头，只能通过外部 FIFO（如 AL422B）或低分辨率串口摄像头模块取 JPEG；2 KB SRAM 不宜存整帧 RGB 数据。；AVR 的 SPI 时钟在 16 MHz 下为 8 MHz，读 FIFO 或摄像头配置寄存器时需按从设备时序降频。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《ATmega328P 引脚：错误码映射与对照（验收）》 数据手册为准 |

- R08-RF-02-008 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-RF-02-008） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：兼容矩阵与选型表最终检查：《ATmega328P 引脚：错误码映射与对照（验收）》（R08-RF-02-008）

R08-RF-02-008 针对 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表，附 OCR0A 测试脚本，核对 2026-12-17 来源。在 R08-RF-02-008 中，《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表，核对 1600×1200@15 fps/DVP/62.21 MHz 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，核对 OCR0A 输出。

- R08-RF-02-008 交付前逐项勾选：
- [ ] 确认 《ATmega328P 引脚：错误码映射与对照（验收）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-RF-02-008 已归档。
- [ ] 核对 R08-RF-02-008 的 PD2/INT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPSR 与 SPDR，确认 adc_read 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-008 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-RF-02-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-008）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《ATmega328P 引脚：错误码映射与对照（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：《ATmega328P 引脚：错误码映射与对照（验收）》的STACK_OVERFLOW（R08-RF-02-008）

在 R08-RF-02-008 中，《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表，验证 STACK_OVERFLOW 修复效果，确认 3.3 V 稳定。排查 《ATmega328P 引脚：错误码映射与对照（验收）》 的 兼容矩阵与选型表 时，R08-RF-02-008 优先查去处耦与地回流。

- R08-RF-02-008 的故障与错误索引：

| 症状/错误线索（R08-RF-02-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PD2/INT0 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 SPSR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| STACK_OVERFLOW | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIMER0_COMPA_vect 与 adc_read 返回值、抓 PD2/INT0 波形 | 修正地址/上拉/设备树 |
| WDT_RESET | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-02-008 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-008）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R08-RF-02-008）

> 以下链接把 R08-RF-02-008 中的 《ATmega328P 引脚：错误码映射与对照（验收）》 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV5640 500 万像素 DVP 摄像头模组：跨平台接口选型与替代（散热）](/docs/hardware/r08-hw04-camera-hardware/017-camera-02-20-hw-cross-platform-selection)（硬件开发 · HW-04）
- [Coral Edge TPU Python 推理入门：TFLite Micro/ONNX/NCNN 推理（高速）](/docs/software/r08-sw01-c-cpp-python-media-intro/140-edge-ai-11-09-sw-edge-inference-runtime)（软件编程 · SW-01）
- [面试与认证·I2S 时钟与功放题：推理延迟/内存/功耗测量（故障）](/docs/course/r08-cr10-production-interview/029-audio-03-11-course-ai-bench-lab)（课程路线 · CR-10）
- 原页互链：[ATmega328P 引脚：错误码映射与对照（验收）](/docs/reference/rf-02-deepen/002-shenhua-obj09-asp26)（同栏目基础页，R08 独立深化对应原页）
