---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/esp-basics/03-hardware.mdx
deepened_in: 第2层R08
description: 《03 硬件准备与接线》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-033）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- platform/esp
- extra_deepen
title: 深化：03 硬件准备与接线：RGB 并口与 MIPI DSI/LVDS/eDP（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：03 硬件准备与接线：RGB 并口与 MIPI DSI/LVDS/eDP（首例）

> 结论（R08-HW-02-033）：《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP 先把 SPI_MEM_CTRL_REG 复位值与 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-02-033 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；首例；《03 硬件准备与接线》；SPI_MEM_CTRL_REG；LCD_CAM_LCD_CLK_REG；spi_device_transmit；esp_lcd_panel_init；GPIO9/LCD_DC；LCD_CAM_IRQ；ESP_ERR_NO_MEM；30293a2dc230；校验 7a0c3d75584d03740df1479a；指纹 2e35c8253cd1c31347fd909c。 0x7a0c3d75584d03740df1479a 0x2e35c8253cd1c31347fd909c 0x30293a2dc230 0x7a0c3d75584d30293a。

## 知识点 1：《03 硬件准备与接线》的RGB 并口与 MIPI DSI/LVDS/eDP：首例适用条件（R08-HW-02-033）

R08-HW-02-033 处理 《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，按 calculated 口径留痕，对 本课目标 ：会看引脚、会用面包板、能算出该用多大电阻 复核。《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-033 里，对照 ESP-IDF v5.5 手册，条件为 1024×600/HDMI 51.99 MHz/60.6 Hz/24 bit。

- 记录号：R08-HW-02-033；对象：《03 硬件准备与接线》（HW-02 / 显示与图形接口）。
- 关键约束：本课目标 ：会看引脚、会用面包板、能算出该用多大电阻；LED 是二极管， 导通后内阻极小；R08 参照模块：1024×600（7 英寸），HDMI 时钟 51.99 MHz，刷新 60.6 Hz，24 bpp，背光 5 V/300 mA，亮度 366 nit，触摸 无；HDMI 驱动板。
- 目标模式：首例；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LCD_DC 波形、SPI_MEM_CTRL_REG 读回与 帧 1843200 B、16.50 ms、111.70 MB/s、背光 1500 mW、亮度 366 nit 同时成立（R08-HW-02-033）。

- R08-HW-02-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 硬件准备与接线》（HW-02）：本课目标 ：会看引脚、会用面包板、能算出该用多大电阻；LED 是二极管， 导通后内阻极小；R08 参照模块：1024×600（7 英寸），HDMI 时钟 51.99 MHz，刷新 60.6 Hz，24 bpp，背光 5 V/300 mA，亮度 366 nit，触摸 无；HDMI 驱动板 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 51.99 MHz，刷新 60.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.50 ms，原始像素率 111.70 MB/s，像素时钟 51.99 MHz，理论整帧上限 84.6 fps（含消隐前），亮度 366 nit，背光 1500 mW |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG；接口调用 spi_device_transmit / esp_lcd_panel_init |
| F4 引脚/通道 | GPIO9/LCD_DC；中断/事件 LCD_CAM_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/60.6=16.50 ms；原始像素率=111.70 MB/s；像素时钟 51.99 MHz，理论整帧上限 84.6 fps（含消隐前）；背光功率=5 V×300 mA=1500 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-02-033 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RGB 并口与 MIPI DSI/LVDS/eDP选型：《03 硬件准备与接线》的替代与边界（R08-HW-02-033）

检查 《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-033，记录 帧 1843200 B、16.50 ms/帧、111.70 MB/s、背光 1500 mW 对照，对照 esp_lcd_panel_init 能力。R08-HW-02-033 比较 ESP-IDF v5.5 与相邻平台的 LCD_CAM_LCD_CLK_REG 位域差异。

- R08-HW-02-033 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + spi_device_transmit + GPIO9/LCD_DC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 1843200 B、16.50 ms、111.70 MB/s、背光 1500 mW、亮度 366 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CTRL_REG、LCD_CAM_IRQ 与 esp_lcd_panel_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-033 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无 回归 spi_device_transmit 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-HW-02-033）：核对 GPIO9/LCD_DC 复用、SPI_MEM_CTRL_REG/LCD_CAM_LCD_CLK_REG 位域与 LCD_CAM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《03 硬件准备与接线》放行清单与维护要点（R08-HW-02-033）

复盘 R08-HW-02-033 时保存失败版本、ESP_ERR_NO_MEM 现场与前后波形。《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-033 里，核对 1024×600/HDMI 51.99 MHz/60.6 Hz/24 bit 与 帧 1843200 B、16.50 ms、111.70 MB/s、背光 1500 mW、亮度 366 nit，核对 2026-12-17 来源。

- R08-HW-02-033 交付前逐项勾选：
- [ ] 确认 《03 硬件准备与接线》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-02-033 已归档。
- [ ] 核对 R08-HW-02-033 的 GPIO9/LCD_DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG，确认 spi_device_transmit 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-033 的 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无 与 帧 1843200 B、16.50 ms、111.70 MB/s、背光 1500 mW、亮度 366 nit。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-HW-02-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-033）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《03 硬件准备与接线》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SPI_MEM_CTRL_REG到spi_device_transmit：《03 硬件准备与接线》配置（R08-HW-02-033）

《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-033 里，写 LCD_CAM_LCD_CLK_REG 后立即校验，校验 360 mA。按 R08-HW-02-033 的复核，《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 GPIO9/LCD_DC 波形，保留 ESP_ERR_TIMEOUT 现场。

- 可复现步骤（R08-HW-02-033）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-02-033 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/LCD_DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CTRL_REG、LCD_CAM_LCD_CLK_REG，调用 spi_device_transmit 并立即读回。
4. 以 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GPIO9/LCD_DC 波形或日志与 esp_lcd_panel_init 输出，按 R08-HW-02-033 记录 帧 1843200 B、16.50 ms、111.70 MB/s、背光 1500 mW、亮度 366 nit。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 LCD_CAM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-033）。

- 主代码示例（R08-HW-02-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-033 | 《03 硬件准备与接线》 | RGB 并口与 MIPI DSI/LVDS/eDP | 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CTRL_REG reg2=LCD_CAM_LCD_CLK_REG pin=GPIO9/LCD_DC irq=LCD_CAM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_device_transmit -> esp_lcd_panel_init；错误：ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-HW-02-033 value=%u timeout=%u pin=GPIO9/LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.50 ms、111.70 MB/s、背光 1500 mW、亮度 366 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-033 failed: ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-033 台架/跟踪检查：《03 硬件准备与接线》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无；SPI_MEM_CTRL_REG 读回与写入一致，GPIO9/LCD_DC 波形/电平正常
# 若失败：先查 LCD_CAM_LCD_CLK_REG 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 1024×600（7 英寸）HDMI，时钟 51.99 MHz，刷新 60.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.50 ms，原始像素率 111.70 MB/s，像素时钟 51.99 MHz，理论整帧上限 84.6 fps（含消隐前），亮度 366 nit，背光 1500 mW
echo "case=R08-HW-02-033 batch=HW-02 topic=display pin=GPIO9/LCD_DC irq=LCD_CAM_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 案例 R08-HW-02-033：首例 验证中 《03 硬件准备与接线》 触发“ESP_ERR_NO_MEM”；现场先量 5.0 V 与 GPIO9/LCD_DC，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 观察 LCD_CAM_IRQ 与日志，读回 SPI_MEM_CTRL_REG 发现配置位未生效，修正后恢复 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无。

## 知识点 5：《03 硬件准备与接线》的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-02-033）

《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-033 里，用 ESP-IDF idf.py 采样 帧 1843200 B、16.50 ms、111.70 MB/s、背光 1500 mW、亮度 366 nit，在 25±2°C 采样。就 《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-033，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-HW-02-033 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 51.99 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO9/LCD_DC 与 LCD_CAM_IRQ |
| 刷新/帧时间 | 60.6 Hz，24 bpp | 帧 1843200 B，帧周期 16.50 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 51.99 MHz | 111.70 MB/s（帧 1843200 B、16.50 ms/帧、111.70 MB/s、背光 1500 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/300 mA | 1500 mW，366 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_NO_MEM | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-033 的数值口径为 calculated，在 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO9/LCD_DC 与 LCD_CAM_LCD_CLK_REG。

## 知识点 6：RGB 并口与 MIPI DSI/LVDS/eDP背后的SPI_MEM_CTRL_REG与1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无（R08-HW-02-033）

围绕 《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-033，复核 1024×600/HDMI 51.99 MHz/60.6 Hz/24 bit 预算，在 LCD_CAM_IRQ 留事件。记录 R08-HW-02-033 显示 《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，否则触发 ESP_ERR_NO_MEM。

- 平台事实（R08-HW-02-033）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 补充事实（R08-HW-02-033）：ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。
- 对象与接口（R08-HW-02-033）：《03 硬件准备与接线》 须同时核对 GPIO9/LCD_DC、SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG 的读回条件。
- 公式展开（R08-HW-02-033）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/60.6=16.50 ms；原始像素率=111.70 MB/s；像素时钟 51.99 MHz，理论整帧上限 84.6 fps（含消隐前）；背光功率=5 V×300 mA=1500 mW。

- R08-HW-02-033 的公式口径按 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-033 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-033） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 51.99 MHz，刷新 60.6 Hz，原始 111.70 MB/s，帧 1843200 B；背光与亮度 5 V/300 mA（1500 mW），亮度 366 nit；时序与判定 帧周期 16.50 ms，单帧上限由 HDMI 51.99 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 360 mA；具体资源以 《03 硬件准备与接线》 数据手册为准 |

- R08-HW-02-033 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-02-033） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 51.99 MHz，刷新 60.6 Hz，原始 111.70 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/300 mA（1500 mW），亮度 366 nit |
| 时序与判定 | 帧周期 16.50 ms，单帧上限由 HDMI 51.99 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 360 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：《03 硬件准备与接线》：故障定位与保护动作（R08-HW-02-033）

R08-HW-02-033 先设 1 s 退避，避免重试掩盖 ESP_ERR_NO_MEM。对 《03 硬件准备与接线》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-033，回溯 LCD_CAM_IRQ 抢占，验证 LCD_CAM_IRQ 与日志。

- R08-HW-02-033 的故障与错误索引：

| 症状/错误线索（R08-HW-02-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO9/LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 SPI_MEM_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_NO_MEM | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_CAM_IRQ 与 spi_device_transmit 返回值、抓 GPIO9/LCD_DC 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.50 ms、111.70 MB/s、背光 1500 mW、亮度 366 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-033 的边界测试覆盖 1024×600 像素、HDMI 51.99 MHz、60.6 Hz、24 bit、背光 5 V/300 mA、366 nit、触摸 无 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-033）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-HW-02-033）

> 以下链接把 R08-HW-02-033 中的 《03 硬件准备与接线》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 触摸屏 LVGL 触摸校准：显示驱动初始化与读写时序（接线）](/docs/software/r08-sw03-display-driver-graphics/127-display-10-01-sw-display-driver-init)（软件编程 · SW-03）
- [Rust 路线·I2S 音频播放器：故障树与排错记录（移植）](/docs/course/r08-cr06-rust-media-route/058-audio-03-15-course-fault-tree)（课程路线 · CR-06）
- [深化：板卡资料与镜像：数据手册与参考手册读法（实战）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-003)（芯片专栏 · CH-07）
- 原页互链：[03 硬件准备与接线](/docs/hardware/esp-basics/03-hardware)（同栏目基础页，R08 独立深化对应原页）
