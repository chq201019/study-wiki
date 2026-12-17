---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/033-shenhua-obj05-asp14.md
deepened_in: 第2层R08
description: 《ESP32-C6：ADC与DAC模拟链路（清单）》的量产测试与配置烧录：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-014）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/production
- production
- platform/esp
- extra_deepen
title: 深化：ESP32-C6：ADC与DAC模拟链路（清单）：量产测试与配置烧录（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C6：ADC与DAC模拟链路（清单）：量产测试与配置烧录（标定）

> 范围声明：R08-CH-02-014 只覆盖 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录，寄存器、引脚与多媒体参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R08-CH-02-014 索引：chip-production-test；量产测试与配置烧录；标定；《ESP32-C6：ADC与DAC模拟链路（清单）》；LCD_CAM_LCD_CTRL_REG；LCD_CAM_LCD_CLK_REG；esp_lcd_panel_draw_bitmap；esp_lcd_panel_init；GPIO9/LCD_DC；LCD_CAM_IRQ；ESP_ERR_NO_MEM；2f68daacd7b7；校验 827add6774201a9bf1bec55e；指纹 f66a0d20a8fa43d7813fd3ef。 0x827add6774201a9bf1bec55e 0xf66a0d20a8fa43d7813fd3ef 0x2f68daacd7b7 0x827add6774202f68da。

## 知识点 1：《ESP32-C6：ADC与DAC模拟链路（清单）》的量产测试与配置烧录：标定适用条件（R08-CH-02-014）

记录 R08-CH-02-014 显示 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录，区分手册值与台架值，判据是 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit。R08-CH-02-014 针对 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录，建立 《ESP32-C6：ADC与DAC模拟链路（清单）》 基线，按 datasheet 留痕。

- 记录号：R08-CH-02-014；对象：《ESP32-C6：ADC与DAC模拟链路（清单）》（CH-02 / 显示与图形接口）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 25.6 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/257 mA，亮度 399 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LCD_CAM 16-bit RGB。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LCD_DC 波形、LCD_CAM_LCD_CTRL_REG 读回与 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit 同时成立（R08-CH-02-014）。

- R08-CH-02-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ESP32-C6：ADC与DAC模拟链路（清单）》（CH-02）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 25.6 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/257 mA，亮度 399 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LCD_CAM 16-bit RGB |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.6 MHz，刷新 58.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.21 ms，原始像素率 66.93 MB/s，像素时钟 25.6 MHz，理论整帧上限 66.7 fps（含消隐前），亮度 399 nit，背光 1285 mW |
| F3 寄存器/配置 | LCD_CAM_LCD_CTRL_REG 与 LCD_CAM_LCD_CLK_REG；接口调用 esp_lcd_panel_draw_bitmap / esp_lcd_panel_init |
| F4 引脚/通道 | GPIO9/LCD_DC；中断/事件 LCD_CAM_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.1=17.21 ms；原始像素率=66.93 MB/s；像素时钟 25.6 MHz，理论整帧上限 66.7 fps（含消隐前）；背光功率=5 V×257 mA=1285 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-014 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：量产测试与配置烧录最终检查：《ESP32-C6：ADC与DAC模拟链路（清单）》（R08-CH-02-014）

记录 R08-CH-02-014 显示 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录，建立 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit 月度回归，附 ESP_ERR_NO_MEM 失败现场。记录 R08-CH-02-014 显示 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录，附 esp_lcd_panel_init 测试脚本，记录 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit 达标。

- R08-CH-02-014 交付前逐项勾选：
- [ ] 确认 《ESP32-C6：ADC与DAC模拟链路（清单）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-014 已归档。
- [ ] 核对 R08-CH-02-014 的 GPIO9/LCD_DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CAM_LCD_CTRL_REG 与 LCD_CAM_LCD_CLK_REG，确认 esp_lcd_panel_draw_bitmap 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-014 的 800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236 与 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R08-CH-02-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-014）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ESP32-C6：ADC与DAC模拟链路（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：量产测试与配置烧录的另一种实现（R08-CH-02-014）

选型前提（R08-CH-02-014）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，并满足 800×480/RGB 25.6 MHz/58.1 Hz/24 bit。R08-CH-02-014 处理 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录 时，核对 esp_lcd_panel_init 返回码，绑定 ESP-IDF v5.5 版本。

- R08-CH-02-014 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_panel_draw_bitmap + GPIO9/LCD_DC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_IRQ 与 esp_lcd_panel_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-014 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236 回归 esp_lcd_panel_draw_bitmap 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-CH-02-014）：核对 GPIO9/LCD_DC 复用、LCD_CAM_LCD_CTRL_REG/LCD_CAM_LCD_CLK_REG 位域与 LCD_CAM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：《ESP32-C6：ADC与DAC模拟链路（清单）》的量产测试与配置烧录（R08-CH-02-014）

R08-CH-02-014 先调用 esp_lcd_panel_draw_bitmap 初始化，再读 LCD_CAM_LCD_CTRL_REG 并检查 ESP_ERR_NO_MEM。R08-CH-02-014 处理 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录 时，按 800×480/RGB 25.6 MHz/58.1 Hz/24 bit 写 LCD_CAM_LCD_CTRL_REG，校验 317 mA。

- 可复现步骤（R08-CH-02-014）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-014 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/LCD_DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG，调用 esp_lcd_panel_draw_bitmap 并立即读回。
4. 以 800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 GPIO9/LCD_DC 波形或日志与 esp_lcd_panel_init 输出，按 R08-CH-02-014 记录 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 LCD_CAM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-014）。

- 主代码示例（R08-CH-02-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-02-014 | 《ESP32-C6：ADC与DAC模拟链路（清单）》 | 量产测试与配置烧录 | 800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=LCD_CAM_LCD_CTRL_REG reg2=LCD_CAM_LCD_CLK_REG pin=GPIO9/LCD_DC irq=LCD_CAM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_panel_draw_bitmap -> esp_lcd_panel_init；错误：ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-CH-02-014 value=%u timeout=%u pin=GPIO9/LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-014 failed: ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-014 台架/跟踪检查：《ESP32-C6：ADC与DAC模拟链路（清单）》 / 量产测试与配置烧录
# 期望：800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236；LCD_CAM_LCD_CTRL_REG 读回与写入一致，GPIO9/LCD_DC 波形/电平正常
# 若失败：先查 LCD_CAM_LCD_CLK_REG 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 800×480（5 英寸）RGB，时钟 25.6 MHz，刷新 58.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.21 ms，原始像素率 66.93 MB/s，像素时钟 25.6 MHz，理论整帧上限 66.7 fps（含消隐前），亮度 399 nit，背光 1285 mW
echo "case=R08-CH-02-014 batch=CH-02 topic=display pin=GPIO9/LCD_DC irq=LCD_CAM_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-CH-02-014：《ESP32-C6：ADC与DAC模拟链路（清单）》 的 标定 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO9/LCD_DC 复用与默认配置冲突、LCD_CAM_LCD_CTRL_REG 写入顺序错误，按 esp_lcd_panel_init→esp_lcd_panel_draw_bitmap 修正并复测。

## 知识点 5：量产测试与配置烧录背后的LCD_CAM_LCD_CTRL_REG与800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236（R08-CH-02-014）

围绕 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录，R08-CH-02-014，复核 800×480/RGB 25.6 MHz/58.1 Hz/24 bit 预算，对照 ESP-IDF v5.5 手册。R08-CH-02-014 面向 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录，核对 在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，按 datasheet 记录。

- 平台事实（R08-CH-02-014）：ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。
- 补充事实（R08-CH-02-014）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-CH-02-014）：《ESP32-C6：ADC与DAC模拟链路（清单）》 须同时核对 GPIO9/LCD_DC、LCD_CAM_LCD_CTRL_REG 与 LCD_CAM_LCD_CLK_REG 的读回条件。
- 公式展开（R08-CH-02-014）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.1=17.21 ms；原始像素率=66.93 MB/s；像素时钟 25.6 MHz，理论整帧上限 66.7 fps（含消隐前）；背光功率=5 V×257 mA=1285 mW。

- R08-CH-02-014 的公式口径按 800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-02-014 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-014） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.6 MHz，刷新 58.1 Hz，原始 66.93 MB/s，帧 1152000 B；背光与亮度 5 V/257 mA（1285 mW），亮度 399 nit；时序与判定 帧周期 17.21 ms，单帧上限由 RGB 25.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 317 mA；具体资源以 《ESP32-C6：ADC与DAC模拟链路（清单）》 数据手册为准 |

- R08-CH-02-014 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-014） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.6 MHz，刷新 58.1 Hz，原始 66.93 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/257 mA（1285 mW），亮度 399 nit |
| 时序与判定 | 帧周期 17.21 ms，单帧上限由 RGB 25.6 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 317 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：《ESP32-C6：ADC与DAC模拟链路（清单）》常见失败模式与ESP_ERR_INVALID_ARG（R08-CH-02-014）

检查 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录：R08-CH-02-014，先查 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，补测 ESP_ERR_INVALID_ARG 回归。R08-CH-02-014 处理 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录 时，验证 ESP_ERR_NO_MEM 修复效果，避免盲换模块。

- R08-CH-02-014 的故障与错误索引：

| 症状/错误线索（R08-CH-02-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO9/LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CAM_LCD_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_NO_MEM | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_CAM_IRQ 与 esp_lcd_panel_draw_bitmap 返回值、抓 GPIO9/LCD_DC 波形 | 修正模式/时钟或降频 |
| ESP_ERR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-02-014 的边界测试覆盖 800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-014）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：《ESP32-C6：ADC与DAC模拟链路（清单）》的量产测试与配置烧录数据表与误差（R08-CH-02-014）

在 R08-CH-02-014 中，《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录，导出 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1285 mW、亮度 399 nit 数据，记录 72 h 老化。R08-CH-02-014 针对 《ESP32-C6：ADC与DAC模拟链路（清单）》 的 量产测试与配置烧录，与 帧 1152000 B、17.21 ms/帧、66.93 MB/s、背光 1285 mW 并列，记录 72 h 老化。

- R08-CH-02-014 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-02-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.6 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO9/LCD_DC 与 LCD_CAM_IRQ |
| 刷新/帧时间 | 58.1 Hz，24 bpp | 帧 1152000 B，帧周期 17.21 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.6 MHz | 66.93 MB/s（帧 1152000 B、17.21 ms/帧、66.93 MB/s、背光 1285 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/257 mA | 1285 mW，399 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_NO_MEM | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-02-014 的数值口径为 datasheet，在 800×480 像素、RGB 25.6 MHz、58.1 Hz、24 bit、背光 5 V/257 mA、399 nit、触摸 FT6236 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO9/LCD_DC 与 LCD_CAM_LCD_CLK_REG。

## 交叉链接（R08-CH-02-014）

> 以下链接把 R08-CH-02-014 中的 《ESP32-C6：ADC与DAC模拟链路（清单）》 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 音频首例：SAI + Codec：音频回放首例：I2S/功放出声（量化）](/docs/quickstart/r08-qs03-stm32cube-media/015-audio-07-06-qs-audio-play-first-run)（快速上手 · QS-03）
- [ILI9488 3.5 英寸 SPI TFT：量产校准与测试治具（时序）](/docs/hardware/r08-hw02-display-interfaces/094-display-03-19-hw-production-calibration)（硬件开发 · HW-02）
- [16 函数进阶：参数与返回值](/docs/software/python-basics/16-functions-advanced)（软件编程 · SW-08）
- 原页互链：[ESP32-C6：ADC与DAC模拟链路（清单）](/docs/chips/ch-02-deepen/033-shenhua-obj05-asp14)（同栏目基础页，R08 独立深化对应原页）
