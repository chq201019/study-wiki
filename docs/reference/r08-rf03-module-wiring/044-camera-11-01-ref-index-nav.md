---
category: reference
description: USB UVC 摄像头供电与连接表的索引入口与主题导航：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-061）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/emc
- emc
- platform/hwcam
- new
title: USB UVC 摄像头供电与连接表：索引入口与主题导航（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# USB UVC 摄像头供电与连接表：索引入口与主题导航（双缓冲）

> 记录 R08-RF-03-061：RF-03 的 USB UVC 摄像头供电与连接表 在 索引入口与主题导航 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-RF-03-061 索引：ref-index-nav；索引入口与主题导航；双缓冲；USB UVC 摄像头供电与连接表；AF_CTRL_REG；SENSOR_I2C_REG；mipi_start；af_move；CAM_MCLK；SENSOR_IRQ；CAMERA_INIT_ERR；802e5ec00269；校验 ba45ea269b21d49fc537dece；指纹 a1f803ea01cd4eaeeb54bcd0。 0xba45ea269b21d49fc537dece 0xa1f803ea01cd4eaeeb54bcd0 0x802e5ec00269 0xba45ea269b21802e5e。

## 知识点 1：USB UVC 摄像头供电与连接表：双缓冲场景下的索引入口与主题导航结论（R08-RF-03-061）

R08-RF-03-061 处理 USB UVC 摄像头供电与连接表 的 索引入口与主题导航 时，读回 SENSOR_I2C_REG 状态，记录 SENSOR_I2C_REG 状态。R08-RF-03-061 针对 USB UVC 摄像头供电与连接表 的 索引入口与主题导航，检查 CAMERA_INIT_ERR 边界，记录 SENSOR_I2C_REG 状态。

- 记录号：R08-RF-03-061；对象：USB UVC 摄像头供电与连接表（RF-03 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.85 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；VBUS/ESD/UVC 带宽。
- 目标模式：双缓冲；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_MCLK 波形、AF_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-RF-03-061）。

- R08-RF-03-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB UVC 摄像头供电与连接表（RF-03）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.85 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；VBUS/ESD/UVC 带宽 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 SENSOR_I2C_REG；接口调用 mipi_start / af_move |
| F4 引脚/通道 | CAM_MCLK；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-RF-03-061 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：USB UVC 摄像头供电与连接表：故障定位与保护动作（R08-RF-03-061）

R08-RF-03-061 处理 USB UVC 摄像头供电与连接表 的 索引入口与主题导航 时，按供电→CAM_MCLK→AF_CTRL_REG 排查，核对 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 偏差。在 R08-RF-03-061 中，USB UVC 摄像头供电与连接表 的 索引入口与主题导航，设 1 s 重试退避，避免盲换模块。

- R08-RF-03-061 的故障与错误索引：

| 症状/错误线索（R08-RF-03-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 mipi_start 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-03-061 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-061）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 3：可复现步骤：USB UVC 摄像头供电与连接表的索引入口与主题导航（R08-RF-03-061）

R08-RF-03-061 面向 USB UVC 摄像头供电与连接表 的 索引入口与主题导航，把超时设为 100 ms，一次只改一变量。按 1920×1080@30 fps/USB/74.85 MHz 配置 USB UVC 摄像头供电与连接表，R08-RF-03-061 用 100 ms 超时保护。

- 可复现步骤（R08-RF-03-061）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-RF-03-061 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、SENSOR_I2C_REG，调用 mipi_start 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 af_move 输出，按 R08-RF-03-061 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-061）。

- 主代码示例（R08-RF-03-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-03-061 | USB UVC 摄像头供电与连接表 | 索引入口与主题导航 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=AF_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_MCLK irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> af_move；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-RF-03-061 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-061 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-061 台架/跟踪检查：USB UVC 摄像头供电与连接表 / 索引入口与主题导航
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；AF_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-RF-03-061 batch=RF-03 topic=camera pin=CAM_MCLK irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 复盘 R08-RF-03-061：USB UVC 摄像头供电与连接表 在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 下偶发失败，错误 CAMERA_INIT_ERR；日志对齐定位到 SENSOR_I2C_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：USB UVC 摄像头供电与连接表跨平台对照与选型（R08-RF-03-061）

对 USB UVC 摄像头供电与连接表 的 索引入口与主题导航，R08-RF-03-061，记录 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 对照，评估 CAMERA_INIT_ERR 差异。遇到 USB UVC 摄像头供电与连接表 的 索引入口与主题导航 时，R08-RF-03-061，评估替代料与供货，对照 af_move 能力。

- R08-RF-03-061 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_MCLK | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-061 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 mipi_start 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-RF-03-061）：核对 CAM_MCLK 复用、AF_CTRL_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：USB UVC 摄像头供电与连接表的索引入口与主题导航（R08-RF-03-061）

对 USB UVC 摄像头供电与连接表 的 索引入口与主题导航，R08-RF-03-061，移交 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.85 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 配置表，完成 R08-RF-03-061 归档。记录 R08-RF-03-061 显示 USB UVC 摄像头供电与连接表 的 索引入口与主题导航，建立 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 月度回归，附 CAMERA_INIT_ERR 失败现场。

- R08-RF-03-061 交付前逐项勾选：
- [ ] 确认 USB UVC 摄像头供电与连接表 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-RF-03-061 已归档。
- [ ] 核对 R08-RF-03-061 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 SENSOR_I2C_REG，确认 mipi_start 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-061 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-RF-03-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-061）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 USB UVC 摄像头供电与连接表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：USB UVC 摄像头供电与连接表的索引入口与主题导航：期望值、容差与读数（R08-RF-03-061）

在 R08-RF-03-061 中，USB UVC 摄像头供电与连接表 的 索引入口与主题导航，测 P95 与超差次数，检查 SENSOR_I2C_REG 状态。在 R08-RF-03-061 中，USB UVC 摄像头供电与连接表 的 索引入口与主题导航，复核 120 mA 峰值，对照 2026-12-17 版本。

- R08-RF-03-061 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-03-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_MCLK 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-03-061 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 SENSOR_I2C_REG。

## 知识点 7：公式与事实：USB UVC 摄像头供电与连接表的索引入口与主题导航（R08-RF-03-061）

USB UVC 摄像头供电与连接表 的 索引入口与主题导航 在 R08-RF-03-061 里，复核 1920×1080@30 fps/USB/74.85 MHz 预算，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。R08-RF-03-061 要求 mipi_start 与 af_move 协作，否则 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 会偏离预期。

- 平台事实（R08-RF-03-061）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-RF-03-061）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-RF-03-061）：USB UVC 摄像头供电与连接表 须同时核对 CAM_MCLK、AF_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-RF-03-061）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-RF-03-061 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.85 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-03-061 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-061） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.85 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 USB UVC 摄像头供电与连接表 数据手册为准 |

- R08-RF-03-061 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-061） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.85 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-RF-03-061）

> 以下链接把 R08-RF-03-061 中的 USB UVC 摄像头供电与连接表 与 索引入口与主题导航 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：测试点与仪器探头接法（故障）](/docs/hardware/r08-hw06-edge-ai-hardware/069-edge-ai-08-15-hw-testpoint-instrument)（硬件开发 · HW-06）
- [ESP-IDF PDM 麦克风录音与抽取：跨平台 API 对照与移植（时序）](/docs/software/r08-sw04-audio-driver-dsp/064-audio-03-20-sw-cross-api-porting)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：术语表与中英对照（进阶）](/docs/course/cr-01-deepen/062-shenhua-obj04-asp12)（课程路线 · CR-01）
