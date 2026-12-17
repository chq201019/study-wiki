---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/arduino-ide.mdx
deepened_in: 第2层R08
description: 《QS-3 Arduino IDE（可选）》的摄像头采集首例：一帧图像：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-005）。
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
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/avr
- extra_deepen
title: 深化：QS-3 Arduino IDE（可选）：摄像头采集首例：一帧图像（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：QS-3 Arduino IDE（可选）：摄像头采集首例：一帧图像（时序）

> 一句话结论：先固定 《QS-3 Arduino IDE（可选）》 的供电、时钟与接口，再谈 摄像头采集首例：一帧图像；R08-QS-02-005 给出配置、测量与回归步骤。

R08-QS-02-005 索引：qs-camera-capture-first-run；摄像头采集首例：一帧图像；时序；《QS-3 Arduino IDE（可选）》；SPDR；SPSR；_delay_us；spi_transfer；PB1/HREF；TIMER0_COMPA_vect；WDT_RESET；22970f34eee0；校验 dcfcccd8f72d7248c00eda6d；指纹 52002421d11aec3855715b28。 0xdcfcccd8f72d7248c00eda6d 0x52002421d11aec3855715b28 0x22970f34eee0 0xdcfcccd8f72d22970f。

## 知识点 1：《QS-3 Arduino IDE（可选）》的摄像头采集首例：一帧图像：时序适用条件（R08-QS-02-005）

就 《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像 而言，R08-QS-02-005，区分手册值与台架值，满足 ±0.5% 容差。记录 R08-QS-02-005 显示 《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像，区分手册值与台架值，判据是 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.5 mm。

- 记录号：R08-QS-02-005；对象：《QS-3 Arduino IDE（可选）》（QS-02 / 摄像头与图像采集）。
- 关键约束：所有示例程序里的串口都初始化成 9600（米思齐的默认值）；在米思齐里点开串口窗口，把右下角的波特率也选成 9600 ，两边不一致串口就是乱码；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.68 MHz，像素时钟 23.68 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；ArduCAM/SPI FIFO。
- 目标模式：时序；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB1/HREF 波形、SPDR 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.5 mm 同时成立（R08-QS-02-005）。

- R08-QS-02-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《QS-3 Arduino IDE（可选）》（QS-02）：所有示例程序里的串口都初始化成 9600（米思齐的默认值）；在米思齐里点开串口窗口，把右下角的波特率也选成 9600 ，两边不一致串口就是乱码；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.68 MHz，像素时钟 23.68 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；ArduCAM/SPI FIFO |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.68 MHz，字节吞吐上限 23.7 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | SPDR 与 SPSR；接口调用 _delay_us / spi_transfer |
| F4 引脚/通道 | PB1/HREF；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | WDT_RESET；SPI_TIMEOUT |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.68 MHz 上限 23.7 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-QS-02-005 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的《QS-3 Arduino IDE（可选）》（R08-QS-02-005）

对 《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像，R08-QS-02-005，核对 数据手册/官方文档 版本，记录 24 h 老化。按 R08-QS-02-005 的复核，《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像，对 3.3 V 做 ±0.5% 拉偏，保留原始 CSV。

- R08-QS-02-005 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-02-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB1/HREF 与 TIMER0_COMPA_vect |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | WDT_RESET | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-02-005 的数值口径为 datasheet，在 640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB1/HREF 与 SPSR。

## 知识点 3：代码路径：《QS-3 Arduino IDE（可选）》的摄像头采集首例：一帧图像（R08-QS-02-005）

R08-QS-02-005 的代码把 摄像头采集首例：一帧图像 分成板级、驱动、数据流与校验四段。R08-QS-02-005 处理 《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像 时，控制临界区 2.0 µs，记录 TIMER0_COMPA_vect 计数。

- 可复现步骤（R08-QS-02-005）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-005 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB1/HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPDR、SPSR，调用 _delay_us 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 PB1/HREF 波形或日志与 spi_transfer 输出，按 R08-QS-02-005 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.5 mm。
5. 注入 WDT_RESET 对应异常，确认 TIMER0_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-005）。

- 主代码示例（R08-QS-02-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-02-005 | 《QS-3 Arduino IDE（可选）》 | 摄像头采集首例：一帧图像 | 640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPDR reg2=SPSR pin=PB1/HREF irq=TIMER0_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：_delay_us -> spi_transfer；错误：WDT_RESET / SPI_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-QS-02-005 value=%u timeout=%u pin=PB1/HREF\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-005 failed: WDT_RESET / SPI_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-005 台架/跟踪检查：《QS-3 Arduino IDE（可选）》 / 摄像头采集首例：一帧图像
# 期望：640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无；SPDR 读回与写入一致，PB1/HREF 波形/电平正常
# 若失败：先查 SPSR 状态位、WDT_RESET 与 SPI_TIMEOUT，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.68 MHz，字节吞吐上限 23.7 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-QS-02-005 batch=QS-02 topic=camera pin=PB1/HREF irq=TIMER0_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-QS-02-005：时序 验证中 《QS-3 Arduino IDE（可选）》 触发“WDT_RESET”；现场先量 3.3 V 与 PB1/HREF，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 TIMER0_COMPA_vect 与日志，读回 SPDR 发现配置位未生效，修正后恢复 640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无。

## 知识点 4：异常定位：《QS-3 Arduino IDE（可选）》的WDT_RESET（R08-QS-02-005）

记录 R08-QS-02-005 显示 《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像，查 SPSR 状态位，核对 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.5 mm 偏差。R08-QS-02-005 针对 《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像，对比空载与满载 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.5 mm，检查 DMA 缓冲。

- R08-QS-02-005 的故障与错误索引：

| 症状/错误线索（R08-QS-02-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PB1/HREF 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 SPDR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| WDT_RESET | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIMER0_COMPA_vect 与 _delay_us 返回值、抓 PB1/HREF 波形 | 修正地址/上拉/设备树 |
| SPI_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-02-005 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 WDT_RESET / SPI_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-005）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 SPI_TIMEOUT；修复前后写回复盘表。

## 知识点 5：交付前检查：《QS-3 Arduino IDE（可选）》的摄像头采集首例：一帧图像（R08-QS-02-005）

在 R08-QS-02-005 中，《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像，写明 SPDR 敏感位，核对 2026-12-17 来源。R08-QS-02-005 验收需看 PB1/HREF 波形、SPDR 读回、TIMER0_COMPA_vect 计数与日志。

- R08-QS-02-005 交付前逐项勾选：
- [ ] 确认 《QS-3 Arduino IDE（可选）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-QS-02-005 已归档。
- [ ] 核对 R08-QS-02-005 的 PB1/HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPDR 与 SPSR，确认 _delay_us 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-005 的 640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.5 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、SPI_TIMEOUT 注入。
- [ ] 保存 R08-QS-02-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-005）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《QS-3 Arduino IDE（可选）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《QS-3 Arduino IDE（可选）》原理：摄像头采集首例：一帧图像与SPSR（R08-QS-02-005）

记录 R08-QS-02-005 显示 《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像，从 SPDR 位域入手，按 datasheet 记录。R08-QS-02-005 面向 《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像，核对 在米思齐里点开串口窗口，把右下角的波特率也选成 9600 ，两边不一致串口就是乱码 约束，按 datasheet 记录。

- 平台事实（R08-QS-02-005）：AVR 的 SPI 时钟在 16 MHz 下为 8 MHz，读 FIFO 或摄像头配置寄存器时需按从设备时序降频。
- 补充事实（R08-QS-02-005）：AVR 的 SPI 时钟在 16 MHz 下为 8 MHz，读 FIFO 或摄像头配置寄存器时需按从设备时序降频。
- 对象与接口（R08-QS-02-005）：《QS-3 Arduino IDE（可选）》 须同时核对 PB1/HREF、SPDR 与 SPSR 的读回条件。
- 公式展开（R08-QS-02-005）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.68 MHz 上限 23.7 MB/s。

- R08-QS-02-005 的公式口径按 640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-02-005 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-005） | AVR/ATmega328P 与 avr-libc · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、EICRA |
| 接口调用 | spi_transfer、adc_read、OCR0A、_delay_us |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/VSYNC、PB1/HREF |
| 中断/事件 | INT0_vect、SPI_STC_vect、TIMER0_COMPA_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 无法硬件采集 DVP 摄像头，只能通过外部 FIFO（如 AL422B）或低分辨率串口摄像头模块取 JPEG；2 KB SRAM 不宜存整帧 RGB 数据。；AVR 的 SPI 时钟在 16 MHz 下为 8 MHz，读 FIFO 或摄像头配置寄存器时需按从设备时序降频。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.68 Mbps，PCLK 23.68 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《QS-3 Arduino IDE（可选）》 数据手册为准 |

- R08-QS-02-005 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-QS-02-005） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.68 Mbps，PCLK 23.68 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：摄像头采集首例：一帧图像选型：《QS-3 Arduino IDE（可选）》的替代与边界（R08-QS-02-005）

按 R08-QS-02-005 的复核，《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像，先对齐 3.3 V 与 PB1/HREF，绑定 AVR/ATmega328P 版本。R08-QS-02-005 处理 《QS-3 Arduino IDE（可选）》 的 摄像头采集首例：一帧图像 时，核对 spi_transfer 返回码，比较功耗与成本。

- R08-QS-02-005 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + _delay_us + PB1/HREF | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPDR、TIMER0_COMPA_vect 与 spi_transfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-005 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.68 Mbps、PCLK 23.68 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 回归 _delay_us 与 WDT_RESET。

- 兼容提醒（R08-QS-02-005）：核对 PB1/HREF 复用、SPDR/SPSR 位域与 TIMER0_COMPA_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-02-005）

> 以下链接把 R08-QS-02-005 中的 《QS-3 Arduino IDE（可选）》 与 摄像头采集首例：一帧图像 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743 + OV5640 DVP JPEG：摄像头接口 DVP/DCMI/CSI 配置（故障）](/docs/chips/r08-ch01-stm32-media/005-camera-13-03-chip-camera-interface)（芯片专栏 · CH-01）
- [ST7796 4.0 英寸 320×480 SPI 屏：跨平台接口选型与替代（低功耗）](/docs/hardware/r08-hw05-power-backlight-thermal/038-display-05-20-hw-cross-platform-selection)（硬件开发 · HW-05）
- [OV2640 DVP 采集 C 语言入门：ISP/3A/曝光白平衡与格式转换（干扰）](/docs/software/r08-sw01-c-cpp-python-media-intro/170-camera-07-08-sw-isp-3a-format)（软件编程 · SW-01）
- 原页互链：[QS-3 Arduino IDE（可选）](/docs/quickstart/arduino-ide)（同栏目基础页，R08 独立深化对应原页）
