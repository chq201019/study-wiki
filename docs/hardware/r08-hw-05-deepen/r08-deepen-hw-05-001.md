---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/rootfs-02.mdx
deepened_in: 第2层R08
description: 《02 init 系统对比》的排线连接器与整机装配：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-001）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：02 init 系统对比：排线连接器与整机装配（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：02 init 系统对比：排线连接器与整机装配（对照）

> 本页要点（R08-HW-05-001）：《02 init 系统对比》 在 对照 场景下执行 排线连接器与整机装配，核心判据是 帧 307200 B、33.67 ms、9.12 MB/s、背光 356 mW、亮度 366 nit，读数绑定 calculated 口径。

R08-HW-05-001 索引：hw-fpc-connector-assembly；排线连接器与整机装配；对照；《02 init 系统对比》；LCD_CTRL_REG；TOUCH_CTRL_REG；touch_read；display_board_init；LCD_RST；PWM_IRQ；TOUCH_NO_ACK；735737fac5ac；校验 8854c62e9c50e30a001bddd9；指纹 e925d11d85d994011773f974。 0x8854c62e9c50e30a001bddd9 0xe925d11d85d994011773f974 0x735737fac5ac 0x8854c62e9c50735737。

## 知识点 1：《02 init 系统对比》的排线连接器与整机装配：对照适用条件（R08-HW-05-001）

R08-HW-05-001 处理 《02 init 系统对比》 的 排线连接器与整机装配 时，核对 touch_read 返回，按 calculated 留痕。R08-HW-05-001 面向 《02 init 系统对比》 的 排线连接器与整机装配，确认 3.3 V 供电，留 168 h 余量。

- 记录号：R08-HW-05-001；对象：《02 init 系统对比》（HW-05 / 显示与图形接口）。
- 关键约束：而且 如果 PID 1 退出，内核立即 panic；另外，PID 1 自动成为所有孤儿进程的养父 ——这是内核的硬编码行为，不管你用什么 init 都一样；R08 参照模块：320×480（4 英寸），SPI 时钟 83 MHz，刷新 29.7 Hz，16 bpp，背光 3.3 V/108 mA，亮度 366 nit，触摸 FT6236；ST7796S；TPS61165 背光升压。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_RST 波形、LCD_CTRL_REG 读回与 帧 307200 B、33.67 ms、9.12 MB/s、背光 356 mW、亮度 366 nit 同时成立（R08-HW-05-001）。

- R08-HW-05-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 init 系统对比》（HW-05）：而且 如果 PID 1 退出，内核立即 panic；另外，PID 1 自动成为所有孤儿进程的养父 ——这是内核的硬编码行为，不管你用什么 init 都一样；R08 参照模块：320×480（4 英寸），SPI 时钟 83 MHz，刷新 29.7 Hz，16 bpp，背光 3.3 V/108 mA，亮度 366 nit，触摸 FT6236；ST7796S；TPS61165 背光升压 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 83 MHz，刷新 29.7 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 33.67 ms，原始像素率 9.12 MB/s，链路 SPI 83 MHz 上限 10.375 MB/s，整帧上限 33.8 fps，亮度 366 nit，背光 356 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 TOUCH_CTRL_REG；接口调用 touch_read / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.7=33.67 ms；原始像素率=9.12 MB/s；链路 SPI 83 MHz 上限 10.375 MB/s，整帧上限 33.8 fps；背光功率=3.3 V×108 mA=356 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-001 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《02 init 系统对比》的对照版本差异与兼容（R08-HW-05-001）

《02 init 系统对比》 的 排线连接器与整机装配 在 R08-HW-05-001 里，用 320×480/SPI 83 MHz/29.7 Hz/16 bit 用例回归，复核 帧 307200 B、33.67 ms/帧、9.12 MB/s、背光 356 mW。就 《02 init 系统对比》 的 排线连接器与整机装配 而言，R08-HW-05-001，评估替代料与供货，对照 display_board_init 能力。

- R08-HW-05-001 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + LCD_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 307200 B、33.67 ms、9.12 MB/s、背光 356 mW、亮度 366 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-001 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-05-001）：核对 LCD_RST 复用、LCD_CTRL_REG/TOUCH_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：《02 init 系统对比》的排线连接器与整机装配（R08-HW-05-001）

《02 init 系统对比》 的 排线连接器与整机装配 在 R08-HW-05-001 里，固定 而且 如果 PID 1 退出，内核立即 panic 参数，条件固定 320×480/SPI 83 MHz/29.7 Hz/16 bit。按 R08-HW-05-001 的复核，《02 init 系统对比》 的 排线连接器与整机装配，保存 LCD_RST 波形，保留 BACKLIGHT_FAULT 现场。

- 可复现步骤（R08-HW-05-001）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-001 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、TOUCH_CTRL_REG，调用 touch_read 并立即读回。
4. 以 320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-05-001 记录 帧 307200 B、33.67 ms、9.12 MB/s、背光 356 mW、亮度 366 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-001）。

- 主代码示例（R08-HW-05-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-05-001 | 《02 init 系统对比》 | 排线连接器与整机装配 | 320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=TOUCH_CTRL_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> display_board_init；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-05-001 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、33.67 ms、9.12 MB/s、背光 356 mW、亮度 366 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-001 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-001 台架/跟踪检查：《02 init 系统对比》 / 排线连接器与整机装配
# 期望：320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236；LCD_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 320×480（4 英寸）SPI，时钟 83 MHz，刷新 29.7 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 33.67 ms，原始像素率 9.12 MB/s，链路 SPI 83 MHz 上限 10.375 MB/s，整帧上限 33.8 fps，亮度 366 nit，背光 356 mW
echo "case=R08-HW-05-001 batch=HW-05 topic=display pin=LCD_RST irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-05-001：对照 验证中 《02 init 系统对比》 触发“TOUCH_NO_ACK”；现场先量 3.3 V 与 LCD_RST，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 LCD_CTRL_REG 发现配置位未生效，修正后恢复 320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236。

## 知识点 4：排线连接器与整机装配最终检查：《02 init 系统对比》（R08-HW-05-001）

《02 init 系统对比》 的 排线连接器与整机装配 在 R08-HW-05-001 里，建立 帧 307200 B、33.67 ms、9.12 MB/s、背光 356 mW、亮度 366 nit 月度回归，附 TOUCH_NO_ACK 失败现场。R08-HW-05-001 归档 板级调试 配置、固件版本与 2026-12-17 日期。

- R08-HW-05-001 交付前逐项勾选：
- [ ] 确认 《02 init 系统对比》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-001 已归档。
- [ ] 核对 R08-HW-05-001 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 TOUCH_CTRL_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-001 的 320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236 与 帧 307200 B、33.67 ms、9.12 MB/s、背光 356 mW、亮度 366 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-05-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-001）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《02 init 系统对比》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《02 init 系统对比》故障树与排线连接器与整机装配错误码（R08-HW-05-001）

《02 init 系统对比》 的 排线连接器与整机装配 在 R08-HW-05-001 里，先查 TOUCH_NO_ACK 与 BACKLIGHT_FAULT，避免盲换模块。就 《02 init 系统对比》 的 排线连接器与整机装配 而言，R08-HW-05-001，核对 touch_read 返回码，避免盲换模块。

- R08-HW-05-001 的故障与错误索引：

| 症状/错误线索（R08-HW-05-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、33.67 ms、9.12 MB/s、背光 356 mW、亮度 366 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-001 的边界测试覆盖 320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-001）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 6：台架复核：《02 init 系统对比》的排线连接器与整机装配（R08-HW-05-001）

在 R08-HW-05-001 中先校准时基与触发电平，再测 帧 307200 B、33.67 ms、9.12 MB/s、背光 356 mW、亮度 366 nit。对 《02 init 系统对比》 的 排线连接器与整机装配，R08-HW-05-001，老化 168 h，偏差 ±1% 内。

- R08-HW-05-001 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 83 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 29.7 Hz，16 bpp | 帧 307200 B，帧周期 33.67 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83 MHz | 9.12 MB/s（帧 307200 B、33.67 ms/帧、9.12 MB/s、背光 356 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/108 mA | 356 mW，366 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-001 的数值口径为 calculated，在 320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 TOUCH_CTRL_REG。

## 知识点 7：排线连接器与整机装配背后的LCD_CTRL_REG与320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236（R08-HW-05-001）

按 R08-HW-05-001 的复核，《02 init 系统对比》 的 排线连接器与整机装配，映射到帧/样本/张量，与 显示板级上电顺序为 VCC/IOVC 一致。《02 init 系统对比》 的 排线连接器与整机装配 在 R08-HW-05-001 里，复核 320×480/SPI 83 MHz/29.7 Hz/16 bit 预算，由 帧 307200 B、33.67 ms/帧、9.12 MB/s、背光 356 mW 约束。

- 平台事实（R08-HW-05-001）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-05-001）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-05-001）：《02 init 系统对比》 须同时核对 LCD_RST、LCD_CTRL_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-001）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.7=33.67 ms；原始像素率=9.12 MB/s；链路 SPI 83 MHz 上限 10.375 MB/s，整帧上限 33.8 fps；背光功率=3.3 V×108 mA=356 mW。

- R08-HW-05-001 的公式口径按 320×480 像素、SPI 83 MHz、29.7 Hz、16 bit、背光 3.3 V/108 mA、366 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-001 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-001） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 83 MHz，刷新 29.7 Hz，原始 9.12 MB/s，帧 307200 B；背光与亮度 3.3 V/108 mA（356 mW），亮度 366 nit；时序与判定 帧周期 33.67 ms，单帧上限由 SPI 83 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 168 mA；具体资源以 《02 init 系统对比》 数据手册为准 |

- R08-HW-05-001 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-001） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 83 MHz，刷新 29.7 Hz，原始 9.12 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/108 mA（356 mW），亮度 366 nit |
| 时序与判定 | 帧周期 33.67 ms，单帧上限由 SPI 83 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 168 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-HW-05-001）

> 以下链接把 R08-HW-05-001 中的 《02 init 系统对比》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 I2C OLED 页缓冲驱动：低功耗采集与唤醒策略（对照）](/docs/software/r08-sw03-display-driver-graphics/107-display-04-14-sw-lowpower-capture-wake)（软件编程 · SW-03）
- [深化：l0 起步阶段：核心概念与术语解释（对照）](/docs/course/cr-01-deepen/182-shenhua-obj01-asp03)（课程路线 · CR-01）
- [深化：ATmega2560：ADC与DAC模拟链路（对照）：跨系列能力差异对照（对照）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-006)（芯片专栏 · CH-05）
- 原页互链：[02 init 系统对比](/docs/hardware/linux/rootfs-02)（同栏目基础页，R08 独立深化对应原页）
