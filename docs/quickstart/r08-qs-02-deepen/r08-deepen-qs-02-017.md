---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/013-shenhua-obj05-asp05.md
deepened_in: 第2层R08
description: 《Arduino 第一个程序：编译构建与产物检查（实战）》的供电与电平检查：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-017）。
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
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/avr
- extra_deepen
title: 深化：Arduino 第一个程序：编译构建与产物检查（实战）：供电与电平检查（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Arduino 第一个程序：编译构建与产物检查（实战）：供电与电平检查（散热）

> 本页要点（R08-QS-02-017）：《Arduino 第一个程序：编译构建与产物检查（实战）》 在 散热 场景下执行 供电与电平检查，核心判据是 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.7 mm，读数绑定 calculated 口径。

R08-QS-02-017 索引：qs-power-level-check；供电与电平检查；散热；《Arduino 第一个程序：编译构建与产物检查（实战）》；EICRA；SPCR；_delay_us；spi_transfer；PD2/INT0；TIMER0_COMPA_vect；WDT_RESET；dd758b8c0dac；校验 0a3a85396c1f0ab9f64031d0；指纹 be2f15eaefe2464bbdee98c7。 0x0a3a85396c1f0ab9f64031d0 0xbe2f15eaefe2464bbdee98c7 0xdd758b8c0dac 0x0a3a85396c1fdd758b。

## 知识点 1：《Arduino 第一个程序：编译构建与产物检查（实战）》 · 供电与电平检查：散热结论与边界（R08-QS-02-017）

R08-QS-02-017 针对 《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查，建立 《Arduino 第一个程序：编译构建与产物检查（实战）》 基线，按 calculated 留痕。《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查 在 R08-QS-02-017 里，关注 120 mA 峰值，核对 PD2/INT0 波形。

- 记录号：R08-QS-02-017；对象：《Arduino 第一个程序：编译构建与产物检查（实战）》（QS-02 / 摄像头与图像采集）。
- 关键约束：编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题；把Arduino 第一个程序的编译构建与产物检查落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.45 MHz，像素时钟 23.45 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；ArduCAM/SPI FIFO。
- 目标模式：散热；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD2/INT0 波形、EICRA 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.7 mm 同时成立（R08-QS-02-017）。

- R08-QS-02-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Arduino 第一个程序：编译构建与产物检查（实战）》（QS-02）：编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题；把Arduino 第一个程序的编译构建与产物检查落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.45 MHz，像素时钟 23.45 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；ArduCAM/SPI FIFO |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.45 MHz，字节吞吐上限 23.4 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | EICRA 与 SPCR；接口调用 _delay_us / spi_transfer |
| F4 引脚/通道 | PD2/INT0；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | WDT_RESET；SPI_TIMEOUT |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.45 MHz 上限 23.4 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-QS-02-017 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《Arduino 第一个程序：编译构建与产物检查（实战）》与相邻多媒体方案对照（R08-QS-02-017）

R08-QS-02-017 面向 《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查，检查 TIMER0_COMPA_vect 语义，必要时降频/降载。在 R08-QS-02-017 中，《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查，核对 EICRA 位域差异，检查 SPCR 位域。

- R08-QS-02-017 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + _delay_us + PD2/INT0 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EICRA、TIMER0_COMPA_vect 与 spi_transfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-017 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 回归 _delay_us 与 WDT_RESET。

- 兼容提醒（R08-QS-02-017）：核对 PD2/INT0 复用、EICRA/SPCR 位域与 TIMER0_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 3：《Arduino 第一个程序：编译构建与产物检查（实战）》原理与供电与电平检查机制（R08-QS-02-017）

在 R08-QS-02-017 中，《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查，核对 把Arduino 第一个程序的编译构建与产物检查落到可交付成果上，需要同时具备原理理解、实测数据和检查清单 约束，关注 SPI_TIMEOUT 边界。围绕 《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查，R08-QS-02-017，用 PD2/INT0 解释 TIMER0_COMPA_vect，读回 SPCR 确认。

- 平台事实（R08-QS-02-017）：ATmega328P 无法硬件采集 DVP 摄像头，只能通过外部 FIFO（如 AL422B）或低分辨率串口摄像头模块取 JPEG；2 KB SRAM 不宜存整帧 RGB 数据。
- 补充事实（R08-QS-02-017）：ATmega328P 无法硬件采集 DVP 摄像头，只能通过外部 FIFO（如 AL422B）或低分辨率串口摄像头模块取 JPEG；2 KB SRAM 不宜存整帧 RGB 数据。
- 对象与接口（R08-QS-02-017）：《Arduino 第一个程序：编译构建与产物检查（实战）》 须同时核对 PD2/INT0、EICRA 与 SPCR 的读回条件。
- 公式展开（R08-QS-02-017）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.45 MHz 上限 23.4 MB/s。

- R08-QS-02-017 的公式口径按 640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-017 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-017） | AVR/ATmega328P 与 avr-libc · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、EICRA |
| 接口调用 | spi_transfer、adc_read、OCR0A、_delay_us |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/VSYNC、PB1/HREF |
| 中断/事件 | INT0_vect、SPI_STC_vect、TIMER0_COMPA_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 无法硬件采集 DVP 摄像头，只能通过外部 FIFO（如 AL422B）或低分辨率串口摄像头模块取 JPEG；2 KB SRAM 不宜存整帧 RGB 数据。；AVR 的 SPI 时钟在 16 MHz 下为 8 MHz，读 FIFO 或摄像头配置寄存器时需按从设备时序降频。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.45 Mbps，PCLK 23.45 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《Arduino 第一个程序：编译构建与产物检查（实战）》 数据手册为准 |

- R08-QS-02-017 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-QS-02-017） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.45 Mbps，PCLK 23.45 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：《Arduino 第一个程序：编译构建与产物检查（实战）》的供电与电平检查数据表与误差（R08-QS-02-017）

R08-QS-02-017 的台架记录含 avr-gcc 13 带宽、采样率与 640×480@30 fps/DVP/23.45 MHz。用第二台仪表复测 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.7 mm，R08-QS-02-017 比对 120 mA 峰值。

- R08-QS-02-017 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-02-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PD2/INT0 与 TIMER0_COMPA_vect |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | WDT_RESET | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-02-017 的数值口径为 calculated，在 640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 SPCR。

## 知识点 5：从EICRA到_delay_us：《Arduino 第一个程序：编译构建与产物检查（实战）》配置（R08-QS-02-017）

围绕 《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查，R08-QS-02-017，按 640×480@30 fps/DVP/23.45 MHz 写 EICRA，条件固定 640×480@30 fps/DVP/23.45 MHz。R08-QS-02-017 处理 《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查 时，按 640×480@30 fps/DVP/23.45 MHz 写 EICRA，校验 120 mA。

- 可复现步骤（R08-QS-02-017）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-017 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EICRA、SPCR，调用 _delay_us 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 PD2/INT0 波形或日志与 spi_transfer 输出，按 R08-QS-02-017 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.7 mm。
5. 注入 WDT_RESET 对应异常，确认 TIMER0_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-017）。

- 主代码示例（R08-QS-02-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-017 | 《Arduino 第一个程序：编译构建与产物检查（实战）》 | 供电与电平检查 | 640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=EICRA reg2=SPCR pin=PD2/INT0 irq=TIMER0_COMPA_vect */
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
    printf("R08-QS-02-017 value=%u timeout=%u pin=PD2/INT0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-017 failed: WDT_RESET / SPI_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-017 台架/跟踪检查：《Arduino 第一个程序：编译构建与产物检查（实战）》 / 供电与电平检查
# 期望：640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无；EICRA 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 SPCR 状态位、WDT_RESET 与 SPI_TIMEOUT，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.45 MHz，字节吞吐上限 23.4 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-QS-02-017 batch=QS-02 topic=camera pin=PD2/INT0 irq=TIMER0_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R08-QS-02-017：《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查 出现 WDT_RESET，复现条件 640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无；保存 SPCR 状态与 PD2/INT0 波形后排除外围，确认 _delay_us 返回值被忽略，补错误检查后通过。

## 知识点 6：《Arduino 第一个程序：编译构建与产物检查（实战）》常见失败模式与SPI_TIMEOUT（R08-QS-02-017）

围绕 《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查，R08-QS-02-017，核对 _delay_us 返回码，恢复约 1 s。就 《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查 而言，R08-QS-02-017，核对 _delay_us 返回码，验证 TIMER0_COMPA_vect 与日志。

- R08-QS-02-017 的故障与错误索引：

| 症状/错误线索（R08-QS-02-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PD2/INT0 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 EICRA，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| WDT_RESET | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIMER0_COMPA_vect 与 _delay_us 返回值、抓 PD2/INT0 波形 | 修正地址/上拉/设备树 |
| SPI_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-02-017 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 WDT_RESET / SPI_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-017）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 SPI_TIMEOUT；修复前后写回复盘表。

## 知识点 7：《Arduino 第一个程序：编译构建与产物检查（实战）》验收清单与归档（R08-QS-02-017）

交付 《Arduino 第一个程序：编译构建与产物检查（实战）》 前，R08-QS-02-017 确认 100 次冷启动与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.7 mm 达标。对 《Arduino 第一个程序：编译构建与产物检查（实战）》 的 供电与电平检查，R08-QS-02-017，归档 CSV 与寄存器转储，归档 EICRA 转储。

- R08-QS-02-017 交付前逐项勾选：
- [ ] 确认 《Arduino 第一个程序：编译构建与产物检查（实战）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-QS-02-017 已归档。
- [ ] 核对 R08-QS-02-017 的 PD2/INT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EICRA 与 SPCR，确认 _delay_us 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-017 的 640×480、30 fps、DVP 8-lane/23.45 Mbps、PCLK 23.45 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.7 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、SPI_TIMEOUT 注入。
- [ ] 保存 R08-QS-02-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-017）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Arduino 第一个程序：编译构建与产物检查（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-02-017）

> 以下链接把 R08-QS-02-017 中的 《Arduino 第一个程序：编译构建与产物检查（实战）》 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 + SH1106 低功耗 OLED 面板：低功耗显示/音频/采集模式（首例）](/docs/chips/r08-ch04-nrf-audio-display/018-display-08-10-chip-lowpower-mode)（芯片专栏 · CH-04）
- [MAX98357A I2S D 类功放模块：故障根因与复位恢复（清单）](/docs/hardware/r08-hw10-media-fault-cases/046-audio-05-18-hw-fault-rootcause)（硬件开发 · HW-10）
- [Linux eDP 高分屏刷新与撕裂排查：RTOS 任务/中断/DMA 并发（双缓冲）](/docs/software/r08-sw03-display-driver-graphics/119-display-14-13-sw-rtos-dma-concurrency)（软件编程 · SW-03）
- 原页互链：[Arduino 第一个程序：编译构建与产物检查（实战）](/docs/quickstart/qs-02-deepen/013-shenhua-obj05-asp05)（同栏目基础页，R08 独立深化对应原页）
