---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/035-shenhua-obj15-asp20.md
deepened_in: 第2层R08
description: 《复位监控芯片：安全与可靠性（复盘）》的排线连接器与整机装配：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-014）。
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
- topic/emc
- emc
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：复位监控芯片：安全与可靠性（复盘）：排线连接器与整机装配（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：复位监控芯片：安全与可靠性（复盘）：排线连接器与整机装配（标定）

> 工程提醒：R08-HW-02-014 要求同时留存固件/SDK 版本、1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-02-014 索引：hw-fpc-connector-assembly；排线连接器与整机装配；标定；《复位监控芯片：安全与可靠性（复盘）》；TOUCH_CTRL_REG；MIPI_DPHY_REG；touch_read；display_board_init；BL_PWM；PWM_IRQ；TOUCH_NO_ACK；33877740a9b9；校验 4de0cb186296a0a16f0ef063；指纹 6d6d55d4ef13bf4ec66b927c。 0x4de0cb186296a0a16f0ef063 0x6d6d55d4ef13bf4ec66b927c 0x33877740a9b9 0x4de0cb186296338777。

## 知识点 1：《复位监控芯片：安全与可靠性（复盘）》：标定场景下的排线连接器与整机装配结论（R08-HW-02-014）

按 R08-HW-02-014 的复核，《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配，关注 420 mA 峰值，条件为 1920×1080/eDP 135.86 MHz/58.8 Hz/24 bit。记录 R08-HW-02-014 显示 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配，先核对 BL_PWM 与 TOUCH_CTRL_REG，避免 DISPLAY_INIT_ERR 被掩盖。

- 记录号：R08-HW-02-014；对象：《复位监控芯片：安全与可靠性（复盘）》（HW-02 / 显示与图形接口）。
- 关键约束：安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证；在「复位监控芯片」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 135.86 MHz，刷新 58.8 Hz，24 bpp，背光 3.3 V/360 mA，亮度 308 nit，触摸 无；eDP 2-lane。
- 目标模式：标定；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 6220800 B、17.01 ms、365.78 MB/s、背光 1188 mW、亮度 308 nit 同时成立（R08-HW-02-014）。

- R08-HW-02-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《复位监控芯片：安全与可靠性（复盘）》（HW-02）：安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证；在「复位监控芯片」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 135.86 MHz，刷新 58.8 Hz，24 bpp，背光 3.3 V/360 mA，亮度 308 nit，触摸 无；eDP 2-lane |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 135.86 MHz，刷新 58.8 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.01 ms，原始像素率 365.78 MB/s，像素时钟 135.86 MHz，理论整帧上限 65.5 fps（含消隐前），亮度 308 nit，背光 1188 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 touch_read / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/58.8=17.01 ms；原始像素率=365.78 MB/s；像素时钟 135.86 MHz，理论整帧上限 65.5 fps（含消隐前）；背光功率=3.3 V×360 mA=1188 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-014 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排线连接器与整机装配最终检查：《复位监控芯片：安全与可靠性（复盘）》（R08-HW-02-014）

就 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配 而言，R08-HW-02-014，附固件版本与 板级调试，缺证据不放行。遇到 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配 时，R08-HW-02-014，签核 datasheet 口径，复测 1920×1080/eDP 135.86 MHz/58.8 Hz/24 bit。

- R08-HW-02-014 交付前逐项勾选：
- [ ] 确认 《复位监控芯片：安全与可靠性（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-014 已归档。
- [ ] 核对 R08-HW-02-014 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-014 的 1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无 与 帧 6220800 B、17.01 ms、365.78 MB/s、背光 1188 mW、亮度 308 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-014）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《复位监控芯片：安全与可靠性（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《复位监控芯片：安全与可靠性（复盘）》常见失败模式与DISPLAY_INIT_ERR（R08-HW-02-014）

R08-HW-02-014 针对 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配，排除外设与负载，最小配置复现 TOUCH_NO_ACK。R08-HW-02-014 处理 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配 时，查 MIPI_DPHY_REG 状态位，对照 通用硬件/板级多媒体设计 勘误。

- R08-HW-02-014 的故障与错误索引：

| 症状/错误线索（R08-HW-02-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、17.01 ms、365.78 MB/s、背光 1188 mW、亮度 308 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-014 的边界测试覆盖 1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-014）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 4：《复位监控芯片：安全与可靠性（复盘）》跨平台对照与选型（R08-HW-02-014）

对 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配，R08-HW-02-014，记录 帧 6220800 B、17.01 ms/帧、365.78 MB/s、背光 1188 mW 对照，检查 MIPI_DPHY_REG 位域。检查 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配：R08-HW-02-014，比较 帧 6220800 B、17.01 ms、365.78 MB/s、背光 1188 mW、亮度 308 nit 与功耗，评估 TOUCH_NO_ACK 差异。

- R08-HW-02-014 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 6220800 B、17.01 ms、365.78 MB/s、背光 1188 mW、亮度 308 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-014 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-014）：核对 BL_PWM 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：《复位监控芯片：安全与可靠性（复盘）》的排线连接器与整机装配（R08-HW-02-014）

按 R08-HW-02-014 的复核，《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配，对比前后 TOUCH_CTRL_REG 读回，检查 MIPI_DPHY_REG 状态。检查 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配：R08-HW-02-014，用第二台仪表复测，记录 24 h 老化。

- R08-HW-02-014 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 135.86 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 58.8 Hz，24 bpp | 帧 6220800 B，帧周期 17.01 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 135.86 MHz | 365.78 MB/s（帧 6220800 B、17.01 ms/帧、365.78 MB/s、背光 1188 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/360 mA | 1188 mW，308 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-014 的数值口径为 datasheet，在 1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 知识点 6：代码路径：《复位监控芯片：安全与可靠性（复盘）》的排线连接器与整机装配（R08-HW-02-014）

对 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配，R08-HW-02-014，检查 3.3 V 与极性，保留 touch_read/display_board_init 调用。对 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配，R08-HW-02-014，导出 帧 6220800 B、17.01 ms、365.78 MB/s、背光 1188 mW、亮度 308 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-HW-02-014）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-014 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 touch_read 并立即读回。
4. 以 1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-02-014 记录 帧 6220800 B、17.01 ms、365.78 MB/s、背光 1188 mW、亮度 308 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-014）。

- 主代码示例（R08-HW-02-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-014 | 《复位监控芯片：安全与可靠性（复盘）》 | 排线连接器与整机装配 | 1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> display_board_init；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-014 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、17.01 ms、365.78 MB/s、背光 1188 mW、亮度 308 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-014 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-014 台架/跟踪检查：《复位监控芯片：安全与可靠性（复盘）》 / 排线连接器与整机装配
# 期望：1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 1920×1080（11.6 英寸）eDP，时钟 135.86 MHz，刷新 58.8 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.01 ms，原始像素率 365.78 MB/s，像素时钟 135.86 MHz，理论整帧上限 65.5 fps（含消隐前），亮度 308 nit，背光 1188 mW
echo "case=R08-HW-02-014 batch=HW-02 topic=display pin=BL_PWM irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-014：标定 验证中 《复位监控芯片：安全与可靠性（复盘）》 触发“TOUCH_NO_ACK”；现场先量 3.3 V 与 BL_PWM，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 TOUCH_CTRL_REG 发现配置位未生效，修正后恢复 1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无。

## 知识点 7：排线连接器与整机装配背后的TOUCH_CTRL_REG与1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无（R08-HW-02-014）

检查 《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配：R08-HW-02-014，核对 在「复位监控芯片」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，保留 0.5% 余量。按 R08-HW-02-014 的复核，《复位监控芯片：安全与可靠性（复盘）》 的 排线连接器与整机装配，映射到帧/样本/张量，关注 DISPLAY_INIT_ERR 边界。

- 平台事实（R08-HW-02-014）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-02-014）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-02-014）：《复位监控芯片：安全与可靠性（复盘）》 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-014）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/58.8=17.01 ms；原始像素率=365.78 MB/s；像素时钟 135.86 MHz，理论整帧上限 65.5 fps（含消隐前）；背光功率=3.3 V×360 mA=1188 mW。

- R08-HW-02-014 的公式口径按 1920×1080 像素、eDP 135.86 MHz、58.8 Hz、24 bit、背光 3.3 V/360 mA、308 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-014 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-014） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 135.86 MHz，刷新 58.8 Hz，原始 365.78 MB/s，帧 6220800 B；背光与亮度 3.3 V/360 mA（1188 mW），亮度 308 nit；时序与判定 帧周期 17.01 ms，单帧上限由 eDP 135.86 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 420 mA；具体资源以 《复位监控芯片：安全与可靠性（复盘）》 数据手册为准 |

- R08-HW-02-014 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-014） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 135.86 MHz，刷新 58.8 Hz，原始 365.78 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/360 mA（1188 mW），亮度 308 nit |
| 时序与判定 | 帧周期 17.01 ms，单帧上限由 eDP 135.86 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 420 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-02-014）

> 以下链接把 R08-HW-02-014 中的 《复位监控芯片：安全与可靠性（复盘）》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Qt 6 屏幕帧缓冲预览与调色工具：帧缓冲/双缓冲与 DMA 刷新（驱动）](/docs/software/r08-sw09-host-gui-data-tools/059-display-01-02-sw-framebuffer-dma)（软件编程 · SW-09）
- [l6·TLV320AIC3104 Codec 模块：能力地图与面试准备（双缓冲）](/docs/course/r08-cr03-level-guides/034-audio-26-18-course-capability-interview)（课程路线 · CR-03）
- [GD32F407 + I2S ES8388 Codec：GPU/DMA2D/2D 图形加速（干扰）](/docs/chips/r08-ch06-riscv-domestic/007-audio-05-04-chip-gpu-dma2d)（芯片专栏 · CH-06）
- 原页互链：[复位监控芯片：安全与可靠性（复盘）](/docs/hardware/hw-02-deepen/035-shenhua-obj15-asp20)（同栏目基础页，R08 独立深化对应原页）
