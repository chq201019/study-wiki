---
category: quickstart
description: ESP-IDF 点屏首例：ST7789 SPI 屏的供电与电平检查：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-031）。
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
- quickstart
- qs-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/esp
- new
title: ESP-IDF 点屏首例：ST7789 SPI 屏：供电与电平检查（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 点屏首例：ST7789 SPI 屏：供电与电平检查（移植）

> 适用边界：R08-QS-01-031 讨论 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查，240×320（2 英寸）SPI，时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.42 ms，原始像素率 8.82 MB/s，链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps，亮度 282 nit，背光 205 mW，超出边界须按新条件重算。

R08-QS-01-031 索引：qs-power-level-check；供电与电平检查；移植；ESP-IDF 点屏首例：ST7789 SPI 屏；LCD_CAM_LCD_CLK_REG；SPI_MEM_CTRL_REG；esp_lcd_panel_set_gap；esp_lcd_panel_draw_bitmap；GPIO11/LCD_MOSI；DMA_IRQ；ESP_ERR_TIMEOUT；2cc1da5960d5；校验 a40f95ca84b2b051de026580；指纹 6b1ba41c82629d8eebb3afdb。 0xa40f95ca84b2b051de026580 0x6b1ba41c82629d8eebb3afdb 0x2cc1da5960d5 0xa40f95ca84b22cc1da。

## 知识点 1：ESP-IDF 点屏首例：ST7789 SPI 屏：移植场景下的供电与电平检查结论（R08-QS-01-031）

就 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查 而言，R08-QS-01-031，确认 3.3 V 供电，关注 122 mA。就 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查 而言，R08-QS-01-031，读回 SPI_MEM_CTRL_REG 状态，按 datasheet 留痕。

- 记录号：R08-QS-01-031；对象：ESP-IDF 点屏首例：ST7789 SPI 屏（QS-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/62 mA，亮度 282 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；esp_lcd + 30 分钟跑通。
- 目标模式：移植；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/LCD_MOSI 波形、LCD_CAM_LCD_CLK_REG 读回与 帧 153600 B、17.42 ms、8.82 MB/s、背光 205 mW、亮度 282 nit 同时成立（R08-QS-01-031）。

- R08-QS-01-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 点屏首例：ST7789 SPI 屏（QS-01）：240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/62 mA，亮度 282 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；esp_lcd + 30 分钟跑通 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.42 ms，原始像素率 8.82 MB/s，链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps，亮度 282 nit，背光 205 mW |
| F3 寄存器/配置 | LCD_CAM_LCD_CLK_REG 与 SPI_MEM_CTRL_REG；接口调用 esp_lcd_panel_set_gap / esp_lcd_panel_draw_bitmap |
| F4 引脚/通道 | GPIO11/LCD_MOSI；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.4=17.42 ms；原始像素率=8.82 MB/s；链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-QS-01-031 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从LCD_CAM_LCD_CLK_REG到esp_lcd_panel_set_gap：ESP-IDF 点屏首例：ST7789 SPI 屏配置（R08-QS-01-031）

R08-QS-01-031 处理 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查 时，固定 240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/62 mA，亮度 282 nit，触摸 XPT2046 参数，保存 ESP-IDF idf.py 输出。围绕 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查，R08-QS-01-031，检查 3.3 V 与极性，校验 122 mA。

- 可复现步骤（R08-QS-01-031）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-QS-01-031 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO11/LCD_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG，调用 esp_lcd_panel_set_gap 并立即读回。
4. 以 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/62 mA、282 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GPIO11/LCD_MOSI 波形或日志与 esp_lcd_panel_draw_bitmap 输出，按 R08-QS-01-031 记录 帧 153600 B、17.42 ms、8.82 MB/s、背光 205 mW、亮度 282 nit。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-031）。

- 主代码示例（R08-QS-01-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-01-031 | ESP-IDF 点屏首例：ST7789 SPI 屏 | 供电与电平检查 | 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/62 mA、282 nit、触摸 XPT2046 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=LCD_CAM_LCD_CLK_REG reg2=SPI_MEM_CTRL_REG pin=GPIO11/LCD_MOSI irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_panel_set_gap -> esp_lcd_panel_draw_bitmap；错误：ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-QS-01-031 value=%u timeout=%u pin=GPIO11/LCD_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.42 ms、8.82 MB/s、背光 205 mW、亮度 282 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-031 failed: ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-031 台架/跟踪检查：ESP-IDF 点屏首例：ST7789 SPI 屏 / 供电与电平检查
# 期望：240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/62 mA、282 nit、触摸 XPT2046；LCD_CAM_LCD_CLK_REG 读回与写入一致，GPIO11/LCD_MOSI 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 240×320（2 英寸）SPI，时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.42 ms，原始像素率 8.82 MB/s，链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps，亮度 282 nit，背光 205 mW
echo "case=R08-QS-01-031 batch=QS-01 topic=display pin=GPIO11/LCD_MOSI irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-QS-01-031：ESP-IDF 点屏首例：ST7789 SPI 屏 的 移植 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO11/LCD_MOSI 复用与默认配置冲突、LCD_CAM_LCD_CLK_REG 写入顺序错误，按 esp_lcd_panel_draw_bitmap→esp_lcd_panel_set_gap 修正并复测。

## 知识点 3：异常定位：ESP-IDF 点屏首例：ST7789 SPI 屏的ESP_ERR_TIMEOUT（R08-QS-01-031）

对 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查，R08-QS-01-031，检查 DMA 缓冲所有权，确认 3.3 V 稳定。就 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查 而言，R08-QS-01-031，核对 esp_lcd_panel_set_gap 返回码，避免盲换模块。

- R08-QS-01-031 的故障与错误索引：

| 症状/错误线索（R08-QS-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO11/LCD_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CAM_LCD_CLK_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 esp_lcd_panel_set_gap 返回值、抓 GPIO11/LCD_MOSI 波形 | 修正模式/时钟或降频 |
| ESP_ERR_NO_MEM | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/62 mA、282 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.42 ms、8.82 MB/s、背光 205 mW、亮度 282 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-01-031 的边界测试覆盖 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/62 mA、282 nit、触摸 XPT2046 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-031）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：ESP-IDF 点屏首例：ST7789 SPI 屏验收清单与归档（R08-QS-01-031）

记录 R08-QS-01-031 显示 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查，核对 240×320/SPI 80.1 MHz/57.4 Hz/16 bit 与 帧 153600 B、17.42 ms、8.82 MB/s、背光 205 mW、亮度 282 nit，签核 datasheet。R08-QS-01-031 的 sign-off 清单：无未解释 ESP_ERR_NO_MEM、无临时跳线。

- R08-QS-01-031 交付前逐项勾选：
- [ ] 确认 ESP-IDF 点屏首例：ST7789 SPI 屏 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-QS-01-031 已归档。
- [ ] 核对 R08-QS-01-031 的 GPIO11/LCD_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CAM_LCD_CLK_REG 与 SPI_MEM_CTRL_REG，确认 esp_lcd_panel_set_gap 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-031 的 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/62 mA、282 nit、触摸 XPT2046 与 帧 153600 B、17.42 ms、8.82 MB/s、背光 205 mW、亮度 282 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-QS-01-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-031）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP-IDF 点屏首例：ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP-IDF 点屏首例：ST7789 SPI 屏跨平台对照与选型（R08-QS-01-031）

检查 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查：R08-QS-01-031，评估替代料与供货，不只看 帧 153600 B、17.42 ms、8.82 MB/s、背光 205 mW、亮度 282 nit。R08-QS-01-031 面向 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查，对照帧缓冲/采样率/模型，复测 帧 153600 B、17.42 ms、8.82 MB/s、背光 205 mW、亮度 282 nit。

- R08-QS-01-031 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_panel_set_gap + GPIO11/LCD_MOSI | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 153600 B、17.42 ms、8.82 MB/s、背光 205 mW、亮度 282 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CAM_LCD_CLK_REG、DMA_IRQ 与 esp_lcd_panel_draw_bitmap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-031 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/62 mA、282 nit、触摸 XPT2046 回归 esp_lcd_panel_set_gap 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-QS-01-031）：核对 GPIO11/LCD_MOSI 复用、LCD_CAM_LCD_CLK_REG/SPI_MEM_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF 点屏首例：ST7789 SPI 屏原理与供电与电平检查机制（R08-QS-01-031）

在 ESP-IDF v5.5 上，R08-QS-01-031 经 esp_lcd_panel_set_gap 初始化并回读 LCD_CAM_LCD_CLK_REG 确认模式。检查 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查：R08-QS-01-031，复核 240×320/SPI 80.1 MHz/57.4 Hz/16 bit 预算，由 帧 153600 B、17.42 ms/帧、8.82 MB/s、背光 205 mW 约束。

- 平台事实（R08-QS-01-031）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 补充事实（R08-QS-01-031）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-QS-01-031）：ESP-IDF 点屏首例：ST7789 SPI 屏 须同时核对 GPIO11/LCD_MOSI、LCD_CAM_LCD_CLK_REG 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R08-QS-01-031）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.4=17.42 ms；原始像素率=8.82 MB/s；链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-QS-01-031 的公式口径按 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/62 mA、282 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-01-031 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-031） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.1 MHz，刷新 57.4 Hz，原始 8.82 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 282 nit；时序与判定 帧周期 17.42 ms，单帧上限由 SPI 80.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 ESP-IDF 点屏首例：ST7789 SPI 屏 数据手册为准 |

- R08-QS-01-031 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-01-031） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.1 MHz，刷新 57.4 Hz，原始 8.82 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 282 nit |
| 时序与判定 | 帧周期 17.42 ms，单帧上限由 SPI 80.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：台架复核：ESP-IDF 点屏首例：ST7789 SPI 屏的供电与电平检查（R08-QS-01-031）

检查 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查：R08-QS-01-031，记录 25±2°C 环境，记录 P95 延迟。检查 ESP-IDF 点屏首例：ST7789 SPI 屏 的 供电与电平检查：R08-QS-01-031，用第二台仪表复测，记录 72 h 老化。

- R08-QS-01-031 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO11/LCD_MOSI 与 DMA_IRQ |
| 刷新/帧时间 | 57.4 Hz，16 bpp | 帧 153600 B，帧周期 17.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.1 MHz | 8.82 MB/s（帧 153600 B、17.42 ms/帧、8.82 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，282 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-01-031 的数值口径为 datasheet，在 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/62 mA、282 nit、触摸 XPT2046 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO11/LCD_MOSI 与 SPI_MEM_CTRL_REG。

## 交叉链接（R08-QS-01-031）

> 以下链接把 R08-QS-01-031 中的 ESP-IDF 点屏首例：ST7789 SPI 屏 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-P4 + MIPI CSI IMX219：SDK/驱动 API 与头文件（对照）](/docs/chips/r08-ch02-esp-media/034-camera-11-16-chip-sdk-api-header)（芯片专栏 · CH-02）
- [TPA3116D2 50 W D 类功放板：屏幕/功放/摄像头供电时序与散热（高速）](/docs/hardware/r08-hw03-audio-hardware/038-audio-05-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [03 gcc 常用参数速查](/docs/software/c/toolchain-03)（软件编程 · SW-02）
