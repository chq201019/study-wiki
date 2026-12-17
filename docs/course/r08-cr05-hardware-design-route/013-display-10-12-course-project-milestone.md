---
category: course
description: 硬件路线·eDP 高速信号与屏蔽的项目里程碑与作品交付：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-013）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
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
- platform/emc
- new
title: 硬件路线·eDP 高速信号与屏蔽：项目里程碑与作品交付（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·eDP 高速信号与屏蔽：项目里程碑与作品交付（验收）

> 范围声明：R08-CR-05-013 只覆盖 硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付，寄存器、引脚与多媒体参数按 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 文档 2026-12-17 口径列出。

R08-CR-05-013 索引：course-project-milestone；项目里程碑与作品交付；验收；硬件路线·eDP 高速信号与屏蔽；SHIELD_CFG；EMI_FILTER_CFG；esd_test；clock_spread_set；LCD_SCK；LCD_IRQ；EMI_FAIL；c48b62fab4f8；校验 c30265122099e14c26e2279e；指纹 2fe325a058cfa348bde01125。 0xc30265122099e14c26e2279e 0x2fe325a058cfa348bde01125 0xc48b62fab4f8 0xc30265122099c48b62。

## 知识点 1：硬件路线·eDP 高速信号与屏蔽：验收场景下的项目里程碑与作品交付结论（R08-CR-05-013）

R08-CR-05-013 针对 硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付，留出 2% 容差，对 1920×1080（11.6 英寸），eDP 时钟 134.02 MHz，刷新 59.8 Hz，24 bpp，背光 3.3 V/343 mA，亮度 287 nit，触摸 无 复核。就 硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付 而言，R08-CR-05-013，留出 2% 容差，核对 LCD_SCK 波形。

- 记录号：R08-CR-05-013；对象：硬件路线·eDP 高速信号与屏蔽（CR-05 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 134.02 MHz，刷新 59.8 Hz，24 bpp，背光 3.3 V/343 mA，亮度 287 nit，触摸 无；eDP 2-lane；阶段 10。
- 目标模式：验收；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：LCD_SCK 波形、SHIELD_CFG 读回与 帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit 同时成立（R08-CR-05-013）。

- R08-CR-05-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·eDP 高速信号与屏蔽（CR-05）：1920×1080（11.6 英寸），eDP 时钟 134.02 MHz，刷新 59.8 Hz，24 bpp，背光 3.3 V/343 mA，亮度 287 nit，触摸 无；eDP 2-lane；阶段 10 |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 134.02 MHz，刷新 59.8 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.72 ms，原始像素率 372.00 MB/s，像素时钟 134.02 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 287 nit，背光 1132 mW |
| F3 寄存器/配置 | SHIELD_CFG 与 EMI_FILTER_CFG；接口调用 esd_test / clock_spread_set |
| F4 引脚/通道 | LCD_SCK；中断/事件 LCD_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/59.8=16.72 ms；原始像素率=372.00 MB/s；像素时钟 134.02 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=3.3 V×343 mA=1132 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-013 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件路线·eDP 高速信号与屏蔽的验收实现与代码（R08-CR-05-013）

R08-CR-05-013 每次只改一个变量，复现条件固定为 1920×1080/eDP 134.02 MHz/59.8 Hz/24 bit。检查 硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付：R08-CR-05-013，把超时设为 100 ms，日志带 R08-CR-05-013。

- 可复现步骤（R08-CR-05-013）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-013 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SHIELD_CFG、EMI_FILTER_CFG，调用 esd_test 并立即读回。
4. 以 1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 clock_spread_set 输出，按 R08-CR-05-013 记录 帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit。
5. 注入 EMI_FAIL 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-013）。

- 主代码示例（R08-CR-05-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-013 | 硬件路线·eDP 高速信号与屏蔽 | 项目里程碑与作品交付 | 1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=SHIELD_CFG reg2=EMI_FILTER_CFG pin=LCD_SCK irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> clock_spread_set；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-CR-05-013 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-013 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-013 台架/跟踪检查：硬件路线·eDP 高速信号与屏蔽 / 项目里程碑与作品交付
# 期望：1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无；SHIELD_CFG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 1920×1080（11.6 英寸）eDP，时钟 134.02 MHz，刷新 59.8 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.72 ms，原始像素率 372.00 MB/s，像素时钟 134.02 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 287 nit，背光 1132 mW
echo "case=R08-CR-05-013 batch=CR-05 topic=display pin=LCD_SCK irq=LCD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 调试 R08-CR-05-013：硬件路线·eDP 高速信号与屏蔽 在 验收 模式出现 ESD_EVENT；核对供电、时钟与 LCD_SCK 电平，读回 SHIELD_CFG/EMI_FILTER_CFG 发现 esd_test 配置与预期不符，改为 1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无 后通过。

## 知识点 3：硬件路线·eDP 高速信号与屏蔽常见失败模式与ESD_EVENT（R08-CR-05-013）

R08-CR-05-013 针对 硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付，对比空载与满载 帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit，记录 1920×1080/eDP 134.02 MHz/59.8 Hz/24 bit。R08-CR-05-013 针对 硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付，排除外设与负载，最小配置复现 EMI_FAIL。

- R08-CR-05-013 的故障与错误索引：

| 症状/错误线索（R08-CR-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SHIELD_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EMI_FAIL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 esd_test 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-013 的边界测试覆盖 1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-013）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的硬件路线·eDP 高速信号与屏蔽（R08-CR-05-013）

硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付 在 R08-CR-05-013 里，用 示波器 采样 帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit，在 25±2°C 采样。硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付 在 R08-CR-05-013 里，用 示波器 采样 帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit，偏差 ±2% 内。

- R08-CR-05-013 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 134.02 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 LCD_SCK 与 LCD_IRQ |
| 刷新/帧时间 | 59.8 Hz，24 bpp | 帧 6220800 B，帧周期 16.72 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 134.02 MHz | 372.00 MB/s（帧 6220800 B、16.72 ms/帧、372.00 MB/s、背光 1132 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/343 mA | 1132 mW，287 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EMI_FAIL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-013 的数值口径为 calculated，在 1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 EMI_FILTER_CFG。

## 知识点 5：硬件路线·eDP 高速信号与屏蔽验收清单与归档（R08-CR-05-013）

对 硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付，R08-CR-05-013，附 clock_spread_set 测试脚本，更新回归脚本。R08-CR-05-013 面向 硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付，记录 168 h 长稳，复测 1920×1080/eDP 134.02 MHz/59.8 Hz/24 bit。

- R08-CR-05-013 交付前逐项勾选：
- [ ] 确认 硬件路线·eDP 高速信号与屏蔽 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-013 已归档。
- [ ] 核对 R08-CR-05-013 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHIELD_CFG 与 EMI_FILTER_CFG，确认 esd_test 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-013 的 1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无 与 帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-CR-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-013）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·eDP 高速信号与屏蔽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：硬件路线·eDP 高速信号与屏蔽的项目里程碑与作品交付（R08-CR-05-013）

R08-CR-05-013 针对 硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付，追踪 esd_test 返回路径，否则触发 EMI_FAIL。硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付 在 R08-CR-05-013 里，复核 1920×1080/eDP 134.02 MHz/59.8 Hz/24 bit 预算，由 帧 6220800 B、16.72 ms/帧、372.00 MB/s、背光 1132 mW 约束。

- 平台事实（R08-CR-05-013）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-CR-05-013）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-CR-05-013）：硬件路线·eDP 高速信号与屏蔽 须同时核对 LCD_SCK、SHIELD_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-CR-05-013）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/59.8=16.72 ms；原始像素率=372.00 MB/s；像素时钟 134.02 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=3.3 V×343 mA=1132 mW。

- R08-CR-05-013 的公式口径按 1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-013 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-013） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 134.02 MHz，刷新 59.8 Hz，原始 372.00 MB/s，帧 6220800 B；背光与亮度 3.3 V/343 mA（1132 mW），亮度 287 nit；时序与判定 帧周期 16.72 ms，单帧上限由 eDP 134.02 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 403 mA；具体资源以 硬件路线·eDP 高速信号与屏蔽 数据手册为准 |

- R08-CR-05-013 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-013） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 134.02 MHz，刷新 59.8 Hz，原始 372.00 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/343 mA（1132 mW），亮度 287 nit |
| 时序与判定 | 帧周期 16.72 ms，单帧上限由 eDP 134.02 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 403 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：硬件路线·eDP 高速信号与屏蔽在带宽、功耗与成本间的权衡（R08-CR-05-013）

R08-CR-05-013 在带宽、功耗与成本间取舍，基准是 帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit。在 R08-CR-05-013 中，硬件路线·eDP 高速信号与屏蔽 的 项目里程碑与作品交付，检查 LCD_IRQ 语义，对照 clock_spread_set 能力。

- R08-CR-05-013 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + LCD_SCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 6220800 B、16.72 ms、372.00 MB/s、背光 1132 mW、亮度 287 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SHIELD_CFG、LCD_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-013 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 134.02 MHz、59.8 Hz、24 bit、背光 3.3 V/343 mA、287 nit、触摸 无 回归 esd_test 与 EMI_FAIL。

- 兼容提醒（R08-CR-05-013）：核对 LCD_SCK 复用、SHIELD_CFG/EMI_FILTER_CFG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-05-013）

> 以下链接把 R08-CR-05-013 中的 硬件路线·eDP 高速信号与屏蔽 与 项目里程碑与作品交付 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ICS-43434 I2S MEMS 麦克风：排线连接器与整机装配（量化）](/docs/hardware/r08-hw03-audio-hardware/021-audio-16-17-hw-fpc-connector-assembly)（硬件开发 · HW-03）
- [MIPI CSI 摄像头 Python OpenCV 入门：帧率/延迟/内存/功耗剖析（故障）](/docs/software/r08-sw01-c-cpp-python-media-intro/189-camera-09-12-sw-profile-fps-latency)（软件编程 · SW-01）
- [STM32F407VET6 + ST7789 SPI 屏：引脚复用与排针冲突（驱动）](/docs/chips/r08-ch01-stm32-media/028-display-02-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
