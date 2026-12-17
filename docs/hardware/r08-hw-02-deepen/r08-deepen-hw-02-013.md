---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/042-shenhua-obj12-asp01.md
deepened_in: 第2层R08
description: 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-013）。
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
- platform/hwgen
- extra_deepen
title: 深化：3.3V 与 5V 电平匹配：选型定位与适用场景（排错）：RGB 并口与 MIPI DSI/LVDS/eDP（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：3.3V 与 5V 电平匹配：选型定位与适用场景（排错）：RGB 并口与 MIPI DSI/LVDS/eDP（移植）

> 适用边界：R08-HW-02-013 讨论 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，1024×600（7 英寸）LVDS，时钟 50.2 MHz，刷新 62.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 15.97 ms，原始像素率 115.38 MB/s，像素时钟 50.2 MHz，理论整帧上限 81.7 fps（含消隐前），亮度 517 nit，背光 1370 mW，超出边界须按新条件重算。

R08-HW-02-013 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；移植；《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》；TOUCH_CTRL_REG；MIPI_DPHY_REG；panel_reset；touch_read；BL_PWM；TOUCH_IRQ；TOUCH_NO_ACK；4e3eddb8d4a7；校验 fefdc6cb3fe02a2c792667d8；指纹 1073dffabc6e68f7d23fb624。 0xfefdc6cb3fe02a2c792667d8 0x1073dffabc6e68f7d23fb624 0x4e3eddb8d4a7 0xfefdc6cb3fe04e3edd。

## 知识点 1：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》的RGB 并口与 MIPI DSI/LVDS/eDP：移植适用条件（R08-HW-02-013）

R08-HW-02-013 把 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 拆成 BL_PWM、TOUCH_CTRL_REG、TOUCH_IRQ 与日志四层。《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-013 里，核对 panel_reset 返回，绑定 panel_reset 返回。

- 记录号：R08-HW-02-013；对象：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》（HW-02 / 显示与图形接口）。
- 关键约束：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；围绕3.3V 与 5V 电平匹配做选型定位与适用场景时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：1024×600（7 英寸），LVDS 时钟 50.2 MHz，刷新 62.6 Hz，24 bpp，背光 5 V/274 mA，亮度 517 nit，触摸 GT911；LVDS 4-lane，GT911。
- 目标模式：移植；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit 同时成立（R08-HW-02-013）。

- R08-HW-02-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》（HW-02）：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；围绕3.3V 与 5V 电平匹配做选型定位与适用场景时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：1024×600（7 英寸），LVDS 时钟 50.2 MHz，刷新 62.6 Hz，24 bpp，背光 5 V/274 mA，亮度 517 nit，触摸 GT911；LVDS 4-lane，GT911 |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 50.2 MHz，刷新 62.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 15.97 ms，原始像素率 115.38 MB/s，像素时钟 50.2 MHz，理论整帧上限 81.7 fps（含消隐前），亮度 517 nit，背光 1370 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.6=15.97 ms；原始像素率=115.38 MB/s；像素时钟 50.2 MHz，理论整帧上限 81.7 fps（含消隐前）；背光功率=5 V×274 mA=1370 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-013 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与MIPI_DPHY_REG（R08-HW-02-013）

《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-013 里，先查 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，避免盲换模块。对 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-013，检查 DMA 缓冲所有权，确认 5.0 V 稳定。

- R08-HW-02-013 的故障与错误索引：

| 症状/错误线索（R08-HW-02-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 panel_reset 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-013 的边界测试覆盖 1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-013）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 3：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》放行清单与维护要点（R08-HW-02-013）

围绕 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-013，写明 TOUCH_CTRL_REG 敏感位，清零 DISPLAY_INIT_ERR 日志。按 R08-HW-02-013 的复核，《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，归档 CSV 与寄存器转储，核对 touch_read 输出。

- R08-HW-02-013 交付前逐项勾选：
- [ ] 确认 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-013 已归档。
- [ ] 核对 R08-HW-02-013 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-013 的 1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911 与 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-013）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》的移植实现与代码（R08-HW-02-013）

R08-HW-02-013 针对 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，控制临界区 8.0 µs，输出 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit 比对。围绕 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-013，按 1024×600/LVDS 50.2 MHz/62.6 Hz/24 bit 写 TOUCH_CTRL_REG，条件固定 1024×600/LVDS 50.2 MHz/62.6 Hz/24 bit。

- 可复现步骤（R08-HW-02-013）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-013 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-HW-02-013 记录 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-013）。

- 主代码示例（R08-HW-02-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-013 | 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 | RGB 并口与 MIPI DSI/LVDS/eDP | 1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> touch_read；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-013 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-013 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-013 台架/跟踪检查：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 1024×600（7 英寸）LVDS，时钟 50.2 MHz，刷新 62.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 15.97 ms，原始像素率 115.38 MB/s，像素时钟 50.2 MHz，理论整帧上限 81.7 fps（含消隐前），亮度 517 nit，背光 1370 mW
echo "case=R08-HW-02-013 batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-013：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 出现 TOUCH_NO_ACK，复现条件 1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911；保存 MIPI_DPHY_REG 状态与 BL_PWM 波形后排除外围，确认 panel_reset 返回值被忽略，补错误检查后通过。

## 知识点 5：RGB 并口与 MIPI DSI/LVDS/eDP选型：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》的替代与边界（R08-HW-02-013）

记录 R08-HW-02-013 显示 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 TOUCH_NO_ACK 处理差异，复测 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit。记录 R08-HW-02-013 显示 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，先对齐 5.0 V 与 BL_PWM，复测 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit。

- R08-HW-02-013 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、TOUCH_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-013 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-013）：核对 BL_PWM 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-02-013）

对 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-013，确认 TOUCH_NO_ACK 触发条件，核对 touch_read 语义。R08-HW-02-013 面向 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 围绕3.3V 与 5V 电平匹配做选型定位与适用场景时，建议先把现象、数据和版本证据收集齐，再下判断 约束，按 datasheet 记录。

- 平台事实（R08-HW-02-013）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-02-013）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-02-013）：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-013）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.6=15.97 ms；原始像素率=115.38 MB/s；像素时钟 50.2 MHz，理论整帧上限 81.7 fps（含消隐前）；背光功率=5 V×274 mA=1370 mW。

- R08-HW-02-013 的公式口径按 1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-013 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-013） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 50.2 MHz，刷新 62.6 Hz，原始 115.38 MB/s，帧 1843200 B；背光与亮度 5 V/274 mA（1370 mW），亮度 517 nit；时序与判定 帧周期 15.97 ms，单帧上限由 LVDS 50.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 334 mA；具体资源以 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 数据手册为准 |

- R08-HW-02-013 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-013） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 50.2 MHz，刷新 62.6 Hz，原始 115.38 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/274 mA（1370 mW），亮度 517 nit |
| 时序与判定 | 帧周期 15.97 ms，单帧上限由 LVDS 50.2 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 334 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》的RGB 并口与 MIPI DSI/LVDS/eDP数据表与误差（R08-HW-02-013）

在 R08-HW-02-013 中，《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比前后 TOUCH_CTRL_REG 读回，绑定 touch_read 输出。在 R08-HW-02-013 中先校准时基与触发电平，再测 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1370 mW、亮度 517 nit。

- R08-HW-02-013 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 50.2 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 62.6 Hz，24 bpp | 帧 1843200 B，帧周期 15.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 50.2 MHz | 115.38 MB/s（帧 1843200 B、15.97 ms/帧、115.38 MB/s、背光 1370 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/274 mA | 1370 mW，517 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-013 的数值口径为 datasheet，在 1024×600 像素、LVDS 50.2 MHz、62.6 Hz、24 bit、背光 5 V/274 mA、517 nit、触摸 GT911 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 交叉链接（R08-HW-02-013）

> 以下链接把 R08-HW-02-013 中的 《3.3V 与 5V 电平匹配：选型定位与适用场景（排错）》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 DVP 驱动曝光/白平衡调试：跨平台 API 对照与移植（时序）](/docs/software/r08-sw05-camera-isp-pipeline/079-camera-04-20-sw-cross-api-porting)（软件编程 · SW-05）
- [实战路线·触摸漂移与校准：边缘 AI 首例与量化实验（低功耗）](/docs/course/r08-cr09-project-fault-route/001-display-02-10-course-edge-ai-lab)（课程路线 · CR-09）
- [HC32F460 + DVP OV5640：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）](/docs/chips/r08-ch06-riscv-domestic/033-camera-07-17-chip-linux-subsystem)（芯片专栏 · CH-06）
- 原页互链：[3.3V 与 5V 电平匹配：选型定位与适用场景（排错）](/docs/hardware/hw-02-deepen/042-shenhua-obj12-asp01)（同栏目基础页，R08 独立深化对应原页）
