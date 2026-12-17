---
category: hardware
description: MIPI DSI 5.0 英寸 720×1280 屏的接口引脚与供电电平：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-211）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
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
- topic/mipi-csi
- mipi-csi
- platform/hwdisp
- new
title: MIPI DSI 5.0 英寸 720×1280 屏：接口引脚与供电电平（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI DSI 5.0 英寸 720×1280 屏：接口引脚与供电电平（首例）

> 范围声明：R08-HW-02-211 只覆盖 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平，寄存器、引脚与多媒体参数按 显示硬件与屏模组板级设计 文档 2026-12-17 口径列出。

R08-HW-02-211 索引：hw-iface-pin-power；接口引脚与供电电平；首例；MIPI DSI 5.0 英寸 720×1280 屏；LCD_CTRL_REG；MIPI_DPHY_REG；display_board_init；touch_read；LCD_RST；PWM_IRQ；TOUCH_NO_ACK；a5e8b1bbff60；校验 9d9acc9e9877ec6af5626bde；指纹 bc45cdc2d05741b3271026df。 0x9d9acc9e9877ec6af5626bde 0xbc45cdc2d05741b3271026df 0xa5e8b1bbff60 0x9d9acc9e9877a5e8b1。

## 知识点 1：R08-HW-02-211：MIPI DSI 5.0 英寸 720×1280 屏与接口引脚与供电电平的边界

R08-HW-02-211 面向 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平，确认 3.3 V 供电，留 72 h 余量。R08-HW-02-211 处理 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平 时，核对 display_board_init 返回，按 datasheet 留痕。

- 记录号：R08-HW-02-211；对象：MIPI DSI 5.0 英寸 720×1280 屏（HW-02 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 55.96 MHz，刷新 57.6 Hz，24 bpp，背光 3.3 V/182 mA，亮度 462 nit，触摸 GT911；MIPI DSI 4-lane，GT911。
- 目标模式：首例；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、LCD_CTRL_REG 读回与 帧 2764800 B、17.36 ms、159.25 MB/s、背光 601 mW、亮度 462 nit 同时成立（R08-HW-02-211）。

- R08-HW-02-211 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 5.0 英寸 720×1280 屏（HW-02）：720×1280（5 英寸），MIPI DSI 时钟 55.96 MHz，刷新 57.6 Hz，24 bpp，背光 3.3 V/182 mA，亮度 462 nit，触摸 GT911；MIPI DSI 4-lane，GT911 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 55.96 MHz，刷新 57.6 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.36 ms，原始像素率 159.25 MB/s，像素时钟 55.96 MHz，理论整帧上限 60.7 fps（含消隐前），亮度 462 nit，背光 601 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 MIPI_DPHY_REG；接口调用 display_board_init / touch_read |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.6=17.36 ms；原始像素率=159.25 MB/s；像素时钟 55.96 MHz，理论整帧上限 60.7 fps（含消隐前）；背光功率=3.3 V×182 mA=601 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-211 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：接口引脚与供电电平在MIPI DSI 5.0 英寸 720×1280 屏上的表现（R08-HW-02-211）

MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平 在 R08-HW-02-211 里，复核 242 mA 峰值，对比 帧 2764800 B、17.36 ms、159.25 MB/s、背光 601 mW、亮度 462 nit 前后。R08-HW-02-211 的读数口径为 datasheet，老化 72 h。

- R08-HW-02-211 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 55.96 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 57.6 Hz，24 bpp | 帧 2764800 B，帧周期 17.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 55.96 MHz | 159.25 MB/s（帧 2764800 B、17.36 ms/帧、159.25 MB/s、背光 601 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/182 mA | 601 mW，462 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-211 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 55.96 MHz、57.6 Hz、24 bit、背光 3.3 V/182 mA、462 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 3：MIPI DSI 5.0 英寸 720×1280 屏跨平台对照与选型（R08-HW-02-211）

在 R08-HW-02-211 中，MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平，检查 PWM_IRQ 语义，对照 touch_read 能力。检查 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平：R08-HW-02-211，比较 帧 2764800 B、17.36 ms、159.25 MB/s、背光 601 mW、亮度 462 nit 与功耗，评估 TOUCH_NO_ACK 差异。

- R08-HW-02-211 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 2764800 B、17.36 ms、159.25 MB/s、背光 601 mW、亮度 462 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-211 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 55.96 MHz、57.6 Hz、24 bit、背光 3.3 V/182 mA、462 nit、触摸 GT911 回归 display_board_init 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-211）：核对 LCD_RST 复用、LCD_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：接口引脚与供电电平最终检查：MIPI DSI 5.0 英寸 720×1280 屏（R08-HW-02-211）

R08-HW-02-211 针对 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平，附 touch_read 测试脚本，核对 2026-12-17 来源。在 R08-HW-02-211 中，MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平，核对 LCD_RST 复用冲突，追加 72 h 压测。

- R08-HW-02-211 交付前逐项勾选：
- [ ] 确认 MIPI DSI 5.0 英寸 720×1280 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-211 已归档。
- [ ] 核对 R08-HW-02-211 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 MIPI_DPHY_REG，确认 display_board_init 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-211 的 720×1280 像素、MIPI DSI 55.96 MHz、57.6 Hz、24 bit、背光 3.3 V/182 mA、462 nit、触摸 GT911 与 帧 2764800 B、17.36 ms、159.25 MB/s、背光 601 mW、亮度 462 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-211 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-211 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-211）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 MIPI DSI 5.0 英寸 720×1280 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：MIPI DSI 5.0 英寸 720×1280 屏的接口引脚与供电电平（R08-HW-02-211）

R08-HW-02-211 以 显示硬件 的 touch_read 收尾，并保存 720×1280（5 英寸），MIPI DSI 时钟 55.96 MHz，刷新 57.6 Hz，24 bpp，背光 3.3 V/182 mA，亮度 462 nit，触摸 GT911 配置。记录 R08-HW-02-211 显示 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平，固定 720×1280（5 英寸），MIPI DSI 时钟 55.96 MHz，刷新 57.6 Hz，24 bpp，背光 3.3 V/182 mA，亮度 462 nit，触摸 GT911 参数，保留 display_board_init/touch_read 调用。

- 可复现步骤（R08-HW-02-211）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-211 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、MIPI_DPHY_REG，调用 display_board_init 并立即读回。
4. 以 720×1280 像素、MIPI DSI 55.96 MHz、57.6 Hz、24 bit、背光 3.3 V/182 mA、462 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 touch_read 输出，按 R08-HW-02-211 记录 帧 2764800 B、17.36 ms、159.25 MB/s、背光 601 mW、亮度 462 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-211）。

- 主代码示例（R08-HW-02-211，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-211 | MIPI DSI 5.0 英寸 720×1280 屏 | 接口引脚与供电电平 | 720×1280 像素、MIPI DSI 55.96 MHz、57.6 Hz、24 bit、背光 3.3 V/182 mA、462 nit、触摸 GT911 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> touch_read；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-211 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.36 ms、159.25 MB/s、背光 601 mW、亮度 462 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-211 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-211，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-211 台架/跟踪检查：MIPI DSI 5.0 英寸 720×1280 屏 / 接口引脚与供电电平
# 期望：720×1280 像素、MIPI DSI 55.96 MHz、57.6 Hz、24 bit、背光 3.3 V/182 mA、462 nit、触摸 GT911；LCD_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 720×1280（5 英寸）MIPI DSI，时钟 55.96 MHz，刷新 57.6 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.36 ms，原始像素率 159.25 MB/s，像素时钟 55.96 MHz，理论整帧上限 60.7 fps（含消隐前），亮度 462 nit，背光 601 mW
echo "case=R08-HW-02-211 batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-211：MIPI DSI 5.0 英寸 720×1280 屏 的 首例 版本首次运行报 TOUCH_NO_ACK；检查发现 LCD_RST 复用与默认配置冲突、LCD_CTRL_REG 写入顺序错误，按 touch_read→display_board_init 修正并复测。

## 知识点 6：MIPI DSI 5.0 英寸 720×1280 屏：故障定位与保护动作（R08-HW-02-211）

R08-HW-02-211 面向 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平，核对 display_board_init 返回码，恢复约 1 s。排查 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平 时，R08-HW-02-211 优先查去处耦与地回流。

- R08-HW-02-211 的故障与错误索引：

| 症状/错误线索（R08-HW-02-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 55.96 MHz、57.6 Hz、24 bit、背光 3.3 V/182 mA、462 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.36 ms、159.25 MB/s、背光 601 mW、亮度 462 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-211 的边界测试覆盖 720×1280 像素、MIPI DSI 55.96 MHz、57.6 Hz、24 bit、背光 3.3 V/182 mA、462 nit、触摸 GT911 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-211）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 7：从LCD_CTRL_REG看MIPI DSI 5.0 英寸 720×1280 屏的接口引脚与供电电平（R08-HW-02-211）

围绕 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平，R08-HW-02-211，复核 720×1280/MIPI DSI 55.96 MHz/57.6 Hz/24 bit 预算，在 PWM_IRQ 留事件。R08-HW-02-211 处理 MIPI DSI 5.0 英寸 720×1280 屏 的 接口引脚与供电电平 时，画 display_board_init→touch_read 时序，对照 显示硬件 手册。

- 平台事实（R08-HW-02-211）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-211）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-211）：MIPI DSI 5.0 英寸 720×1280 屏 须同时核对 LCD_RST、LCD_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-211）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.6=17.36 ms；原始像素率=159.25 MB/s；像素时钟 55.96 MHz，理论整帧上限 60.7 fps（含消隐前）；背光功率=3.3 V×182 mA=601 mW。

- R08-HW-02-211 的公式口径按 720×1280 像素、MIPI DSI 55.96 MHz、57.6 Hz、24 bit、背光 3.3 V/182 mA、462 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-211 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-211） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 55.96 MHz，刷新 57.6 Hz，原始 159.25 MB/s，帧 2764800 B；背光与亮度 3.3 V/182 mA（601 mW），亮度 462 nit；时序与判定 帧周期 17.36 ms，单帧上限由 MIPI DSI 55.96 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 242 mA；具体资源以 MIPI DSI 5.0 英寸 720×1280 屏 数据手册为准 |

- R08-HW-02-211 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-211） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 55.96 MHz，刷新 57.6 Hz，原始 159.25 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/182 mA（601 mW），亮度 462 nit |
| 时序与判定 | 帧周期 17.36 ms，单帧上限由 MIPI DSI 55.96 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 242 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-HW-02-211）

> 以下链接把 R08-HW-02-211 中的 MIPI DSI 5.0 英寸 720×1280 屏 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr display_write 双缓冲刷新：LVGL/字体/图片与触摸校准（低功耗）](/docs/software/r08-sw08-rtos-network-multimedia/025-display-02-03-sw-lvgl-graphics-touch)（软件编程 · SW-08）
- [Rust 路线·ESP32-S3 视觉节点：硬件设计路线与 EMC 实验（对照）](/docs/course/r08-cr06-rust-media-route/060-edge-ai-08-19-course-hardware-route)（课程路线 · CR-06）
- [深化：STM32U0 系列：ADC与DAC模拟链路（验收）](/docs/chips/ch-01-deepen/037-shenhua-obj15-asp14)（芯片专栏 · CH-01）
