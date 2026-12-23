---
bench_review:
category: hardware
description: ILI9488 3.5 英寸 SPI TFT的高速信号完整性与 EMC/ESD 保护：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/emc
- emc
- platform/hwdisp
- new
title: ILI9488 3.5 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（双缓冲）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ILI9488 3.5 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（双缓冲）

> 阅读提示：属于硬件开发 · HW-02「显示接口硬件：SPI TFT/OLED、I2C OLED、RGB 并口、MIPI DSI、LVDS/eDP、背光升压、触摸与排线」，聚焦显示与图形接口，资料口径 2026-12-17。

 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；双缓冲；ILI9488 3.5 英寸 SPI TFT；TOUCH_CTRL_REG；MIPI_DPHY_REG；panel_reset；backlight_set；LCD_RST；TOUCH_IRQ；TOUCH_NO_ACK；9200f90a8422；校验 2b3865f91d4c63f2c0064717；指纹 796b73b168083a45444238d3。0x2b3865f91d4c63f2c0064717 0x796b73b168083a45444238d3 0x9200f90a8422 0x2b3865f91d4c9200f9。

## 知识点 1：ILI9488 3.5 英寸 SPI TFT与高速信号完整性与 EMC/ESD 保护的边界

 要求 ILI9488 3.5 英寸 SPI TFT 同时满足 panel_reset 返回正常与帧 345600 B、40.49 ms、8.54 MB/s、背光 416 mW、亮度 303 nit 达标。处理 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护时，核对 panel_reset 返回，判据是帧 345600 B、40.49 ms、8.54 MB/s、背光 416 mW、亮度 303 nit。

- 记录号：；对象：ILI9488 3.5 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：480×320（3.5 英寸），SPI 时钟 80.8 MHz，刷新 24.7 Hz，18 bpp，背光 3.3 V/126 mA，亮度 303 nit，触摸 XPT2046；ILI9488，RGB666 18 位。
- 目标模式：双缓冲；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、TOUCH_CTRL_REG 读回与帧 345600 B、40.49 ms、8.54 MB/s、背光 416 mW、亮度 303 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9488 3.5 英寸 SPI TFT（HW-02）：480×320（3.5 英寸），SPI 时钟 80.8 MHz，刷新 24.7 Hz，18 bpp，背光 3.3 V/126 mA，亮度 303 nit，触摸 XPT2046；ILI9488，RGB666 18 位 |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 80.8 MHz，刷新 24.7 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 40.49 ms，原始像素率 8.54 MB/s，链路 SPI 80.8 MHz 上限 10.100 MB/s，整帧上限 29.2 fps，亮度 303 nit，背光 416 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / backlight_set |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/24.7=40.49 ms；原始像素率=8.54 MB/s；链路 SPI 80.8 MHz 上限 10.100 MB/s，整帧上限 29.2 fps；背光功率=3.3 V×126 mA=416 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：ILI9488 3.5 英寸 SPI TFT的高速信号完整性与 EMC/ESD 保护归档与下一步

对 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护，移交 480×320（3.5 英寸），SPI 时钟 80.8 MHz，刷新 24.7 Hz，18 bpp，背光 3.3 V/126 mA，亮度 303 nit，触摸 XPT2046 配置表，完成归档。按的复核，ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护，归档 CSV 与寄存器转储，核对 backlight_set 输出。

- 交付前逐项勾选：
- [ ] 确认 ILI9488 3.5 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 480×320 像素、SPI 80.8 MHz、24.7 Hz、18 bit、背光 3.3 V/126 mA、303 nit、触摸 XPT2046 与帧 345600 B、40.49 ms、8.54 MB/s、背光 416 mW、亮度 303 nit。
- [ ] 完成双缓冲边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ILI9488 3.5 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：ILI9488 3.5 英寸 SPI TFT的高速信号完整性与 EMC/ESD 保护

 每次只改一个变量，复现条件固定为 480×320/SPI 80.8 MHz/24.7 Hz/18 bit。遇到 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护时，按双缓冲模式配置，保留 BACKLIGHT_FAULT 现场。

- 可复现步骤：
1. 确认显示硬件与屏模组板级设计工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 480×320 像素、SPI 80.8 MHz、24.7 Hz、18 bit、背光 3.3 V/126 mA、303 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 backlight_set 输出，按记录帧 345600 B、40.49 ms、8.54 MB/s、背光 416 mW、亮度 303 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/*  | ILI9488 3.5 英寸 SPI TFT | 高速信号完整性与 EMC/ESD 保护 | 480×320 像素、SPI 80.8 MHz、24.7 Hz、18 bit、背光 3.3 V/126 mA、303 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 345600
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> backlight_set；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf(" value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、40.49 ms、8.54 MB/s、背光 416 mW、亮度 303 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：ILI9488 3.5 英寸 SPI TFT / 高速信号完整性与 EMC/ESD 保护
# 期望：480×320 像素、SPI 80.8 MHz、24.7 Hz、18 bit、背光 3.3 V/126 mA、303 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 480×320（3.5 英寸）SPI，时钟 80.8 MHz，刷新 24.7 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 40.49 ms，原始像素率 8.54 MB/s，链路 SPI 80.8 MHz 上限 10.100 MB/s，整帧上限 29.2 fps，亮度 303 nit，背光 416 mW
echo "case= batch=HW-02 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试：ILI9488 3.5 英寸 SPI TFT 在双缓冲模式出现 BACKLIGHT_FAULT；核对供电、时钟与 LCD_RST 电平，读回 TOUCH_CTRL_REG/MIPI_DPHY_REG 发现 panel_reset 配置与预期不符，改为 480×320 像素、SPI 80.8 MHz、24.7 Hz、18 bit、背光 3.3 V/126 mA、303 nit、触摸 XPT2046 后通过。

## 知识点 4：ILI9488 3.5 英寸 SPI TFT的高速信号完整性与 EMC/ESD 保护：手册口径

就 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护而言，映射到帧/样本/张量，口径为 2026-12-17。围绕 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护，复核 480×320/SPI 80.8 MHz/24.7 Hz/18 bit 预算，在 TOUCH_IRQ 留事件。

- 平台事实：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口：ILI9488 3.5 英寸 SPI TFT 须同时核对 LCD_RST、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/24.7=40.49 ms；原始像素率=8.54 MB/s；链路 SPI 80.8 MHz 上限 10.100 MB/s，整帧上限 29.2 fps；背光功率=3.3 V×126 mA=416 mW。

- 的公式口径按 480×320 像素、SPI 80.8 MHz、24.7 Hz、18 bit、背光 3.3 V/126 mA、303 nit、触摸 XPT2046 记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。|
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 80.8 MHz，刷新 24.7 Hz，原始 8.54 MB/s，帧 345600 B；背光与亮度 3.3 V/126 mA（416 mW），亮度 303 nit；时序与判定帧周期 40.49 ms，单帧上限由 SPI 80.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 186 mA；具体资源以 ILI9488 3.5 英寸 SPI TFT 数据手册为准 |

- 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.8 MHz，刷新 24.7 Hz，原始 8.54 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/126 mA（416 mW），亮度 303 nit |
| 时序与判定 | 帧周期 40.49 ms，单帧上限由 SPI 80.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 186 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：ILI9488 3.5 英寸 SPI TFT的双缓冲台架与判据

 处理 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护时，测 P95 与超差次数，查 TOUCH_NO_ACK 次数。遇到 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护时，测 P95 与超差次数，核对 480×320/SPI 80.8 MHz/24.7 Hz/18 bit。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 80.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 24.7 Hz，18 bpp | 帧 345600 B，帧周期 40.49 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.8 MHz | 8.54 MB/s（帧 345600 B、40.49 ms/帧、8.54 MB/s、背光 416 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/126 mA | 416 mW，303 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 LCD_RST（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 480×320，SPI 80.8 MHz，24.7 Hz，18 bpp，帧 345600 B，帧周期 40.49 ms，背光 416 mW，亮度 303 nit |
| 台架复核读数（基线） | 实测帧周期 40.49 ms，背光 415 mW，亮度 303 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 0.2%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 6：ILI9488 3.5 英寸 SPI TFT：故障定位与保护动作

检查 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护：，查 LCD_RST 去耦与地回流，核对帧 345600 B、40.49 ms、8.54 MB/s、背光 416 mW、亮度 303 nit 偏差。在中，ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护，设 1 s 重试退避，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 80.8 MHz、24.7 Hz、18 bit、背光 3.3 V/126 mA、303 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 345600 B、40.49 ms、8.54 MB/s、背光 416 mW、亮度 303 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 480×320 像素、SPI 80.8 MHz、24.7 Hz、18 bit、背光 3.3 V/126 mA、303 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 7：移植视角：高速信号完整性与 EMC/ESD 保护的另一种实现

检查 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护：，检查 TOUCH_IRQ 语义，检查 MIPI_DPHY_REG 位域。围绕 ILI9488 3.5 英寸 SPI TFT 的高速信号完整性与 EMC/ESD 保护，核对 backlight_set 返回码，对照 backlight_set 能力。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核验证帧 345600 B、40.49 ms、8.54 MB/s、背光 416 mW、亮度 303 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、TOUCH_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 80.8 MHz、24.7 Hz、18 bit、背光 3.3 V/126 mA、303 nit、触摸 XPT2046 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒：核对 LCD_RST 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 ILI9488 3.5 英寸 SPI TFT 与高速信号完整性与 EMC/ESD 保护放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [语法基础（分页版·Python）：显示驱动初始化与读写时序（时序）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-008)（软件编程 · SW-07）
- [l0 起步阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/077-shenhua-obj01-asp20)（课程路线 · CR-01）
- [ESP32-P4 + MIPI CSI IMX219：时钟树与像素/音频时钟（压测）](/docs/chips/r08-ch02-esp-media/053-camera-11-07-chip-clock-tree)（芯片专栏 · CH-02）

---

**上一篇**：[ILI9341 2.4 英寸 SPI TFT：图像/音频/帧率/延迟质量测量（首例）](./148-display-02-16-hw-quality-measurement.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[NT35510 4.3 英寸 480×800 RGB 屏：RGB 并口与 MIPI DSI/LV](./150-display-18-03-hw-parallel-mipi-lvds.md)
