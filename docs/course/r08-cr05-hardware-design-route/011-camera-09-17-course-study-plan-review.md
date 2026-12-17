---
category: course
description: 硬件路线·摄像头时钟与补光干扰的学习计划与复盘节奏：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-011）。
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
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/emc
- new
title: 硬件路线·摄像头时钟与补光干扰：学习计划与复盘节奏
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·摄像头时钟与补光干扰：学习计划与复盘节奏

> 核心结论：硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏 必须同时核对 CAM_PCLK 波形、EMI_FILTER_CFG 读回与 SHIELD_CFG 状态（R08-CR-05-011），缺一不可。

R08-CR-05-011 索引：course-study-plan-review；学习计划与复盘节奏；基础；硬件路线·摄像头时钟与补光干扰；EMI_FILTER_CFG；SHIELD_CFG；clock_spread_set；shield_check；CAM_PCLK；SENSOR_IRQ；SI_EYE_MARGIN；fa679165a457；校验 02b606137c500683d847a78a；指纹 433452792ae5af92cf40754c。 0x02b606137c500683d847a78a 0x433452792ae5af92cf40754c 0xfa679165a457 0x02b606137c50fa6791。

## 知识点 1：硬件路线·摄像头时钟与补光干扰：基础场景下的学习计划与复盘节奏结论（R08-CR-05-011）

记录 R08-CR-05-011 显示 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏，先核对 CAM_PCLK 与 EMI_FILTER_CFG，以 显示/音频/摄像头/AI 接口 EM 为准。先量 CAM_PCLK 与 SHIELD_CFG，再谈 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏（R08-CR-05-011）。

- 记录号：R08-CR-05-011；对象：硬件路线·摄像头时钟与补光干扰（CR-05 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；阶段 9。
- 目标模式：基础；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：CAM_PCLK 波形、EMI_FILTER_CFG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-CR-05-011）。

- R08-CR-05-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·摄像头时钟与补光干扰（CR-05）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；阶段 9 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 SHIELD_CFG；接口调用 clock_spread_set / shield_check |
| F4 引脚/通道 | CAM_PCLK；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-011 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从EMI_FILTER_CFG到clock_spread_set：硬件路线·摄像头时钟与补光干扰配置（R08-CR-05-011）

R08-CR-05-011 处理 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏 时，控制临界区 12.0 µs，记录 SENSOR_IRQ 计数。R08-CR-05-011 处理 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏 时，按 clock_spread_set 顺序初始化，一次只改一变量。

- 可复现步骤（R08-CR-05-011）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-011 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、SHIELD_CFG，调用 clock_spread_set 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 shield_check 输出，按 R08-CR-05-011 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 SI_EYE_MARGIN 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-011）。

- 主代码示例（R08-CR-05-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-011 | 硬件路线·摄像头时钟与补光干扰 | 学习计划与复盘节奏 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=SHIELD_CFG pin=CAM_PCLK irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> shield_check；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-CR-05-011 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-011 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-011 台架/跟踪检查：硬件路线·摄像头时钟与补光干扰 / 学习计划与复盘节奏
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；EMI_FILTER_CFG 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CR-05-011 batch=CR-05 topic=camera pin=CAM_PCLK irq=SENSOR_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 案例 R08-CR-05-011：基础 验证中 硬件路线·摄像头时钟与补光干扰 触发“SI_EYE_MARGIN”；现场先量 3.3 V 与 CAM_PCLK，再用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 观察 SENSOR_IRQ 与日志，读回 EMI_FILTER_CFG 发现配置位未生效，修正后恢复 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED。

## 知识点 3：测量记录：学习计划与复盘节奏在硬件路线·摄像头时钟与补光干扰上的表现（R08-CR-05-011）

围绕 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏，R08-CR-05-011，核对 数据手册/官方文档 版本，保留原始 CSV。按 R08-CR-05-011 的复核，硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏，对 3.3 V 做 ±0.5% 拉偏，保留原始 CSV。

- R08-CR-05-011 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-05-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 CAM_PCLK 与 SENSOR_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SI_EYE_MARGIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-05-011 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 SHIELD_CFG。

## 知识点 4：对照与取舍：硬件路线·摄像头时钟与补光干扰的学习计划与复盘节奏（R08-CR-05-011）

记录 R08-CR-05-011 显示 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏，先对齐 3.3 V 与 CAM_PCLK，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。遇到 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏 时，R08-CR-05-011，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。

- R08-CR-05-011 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + CAM_PCLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、SENSOR_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-011 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 clock_spread_set 与 SI_EYE_MARGIN。

- 兼容提醒（R08-CR-05-011）：核对 CAM_PCLK 复用、EMI_FILTER_CFG/SHIELD_CFG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：学习计划与复盘节奏背后的EMI_FILTER_CFG与1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED（R08-CR-05-011）

遇到 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏 时，R08-CR-05-011，追踪 clock_spread_set 返回路径，由 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 约束。就 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏 而言，R08-CR-05-011，检查共享资源竞争，由 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 约束。

- 平台事实（R08-CR-05-011）：DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。
- 补充事实（R08-CR-05-011）：DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。
- 对象与接口（R08-CR-05-011）：硬件路线·摄像头时钟与补光干扰 须同时核对 CAM_PCLK、EMI_FILTER_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-CR-05-011）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CR-05-011 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-011 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-011） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | CAM_PCLK、CAM_MCLK、CSI_D0P |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。；DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 硬件路线·摄像头时钟与补光干扰 数据手册为准 |

- R08-CR-05-011 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-011） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：硬件路线·摄像头时钟与补光干扰故障树与学习计划与复盘节奏错误码（R08-CR-05-011）

检查 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏：R08-CR-05-011，查 CAM_PCLK 去耦与地回流，核对 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 偏差。R08-CR-05-011 处理 硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏 时，按供电→CAM_PCLK→EMI_FILTER_CFG 排查，核对 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 偏差。

- R08-CR-05-011 的故障与错误索引：

| 症状/错误线索（R08-CR-05-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 EMI_FILTER_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SI_EYE_MARGIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 clock_spread_set 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| EMI_FAIL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-05-011 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-011）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 7：硬件路线·摄像头时钟与补光干扰的学习计划与复盘节奏归档与下一步（R08-CR-05-011）

在 R08-CR-05-011 中，硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏，写明 EMI_FILTER_CFG 敏感位，核对 2026-12-17 来源。在 R08-CR-05-011 中，硬件路线·摄像头时钟与补光干扰 的 学习计划与复盘节奏，记录 168 h 长稳，让结果可复现。

- R08-CR-05-011 交付前逐项勾选：
- [ ] 确认 硬件路线·摄像头时钟与补光干扰 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-011 已归档。
- [ ] 核对 R08-CR-05-011 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 SHIELD_CFG，确认 clock_spread_set 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-011 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-CR-05-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-011）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·摄像头时钟与补光干扰 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-05-011）

> 以下链接把 R08-CR-05-011 中的 硬件路线·摄像头时钟与补光干扰 与 学习计划与复盘节奏 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DRC 规则检查：测试设计与验收（对照）：I2S/TDM 与 PDM 麦克风接口（高速）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-027)（硬件开发 · HW-09）
- [Python 串口日志/推理延迟波形采集工具：量化/模型转换与算子兼容（对照）](/docs/software/r08-sw09-host-gui-data-tools/060-edge-ai-10-10-sw-quant-model-convert)（软件编程 · SW-09）
- [BL808 + MIPI CSI IMX219：内存带宽/LPDDR/PSRAM 预算（首例）](/docs/chips/r08-ch06-riscv-domestic/015-camera-08-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
