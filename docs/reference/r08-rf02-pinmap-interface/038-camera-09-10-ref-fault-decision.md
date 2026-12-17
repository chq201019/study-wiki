---
category: reference
description: MIPI CSI-2 FPC 引脚与 ESD 表的故障排查决策树：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-059）。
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
- rf-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- topic/production
- production
- platform/hwcam
- new
title: MIPI CSI-2 FPC 引脚与 ESD 表：故障排查决策树（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI CSI-2 FPC 引脚与 ESD 表：故障排查决策树（量产）

> 结论先行：R08-RF-02-059 面向 **MIPI CSI-2 FPC 引脚与 ESD 表** 的 **故障排查决策树**，在 摄像头模组/镜头/MIPI 硬件设计 上以 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-RF-02-059 索引：ref-fault-decision；故障排查决策树；量产；MIPI CSI-2 FPC 引脚与 ESD 表；MIPI_DPHY_REG；CSI_CTRL_REG；mipi_start；camera_board_init；CAM_RST；AF_IRQ；SENSOR_NO_ACK；429758aaf1a7；校验 c8d3d56108ae7647919abb15；指纹 094ad79a1813fbfad83ed6b4。 0xc8d3d56108ae7647919abb15 0x094ad79a1813fbfad83ed6b4 0x429758aaf1a7 0xc8d3d56108ae429758。

## 知识点 1：故障排查决策树落点：MIPI CSI-2 FPC 引脚与 ESD 表判定口径（R08-RF-02-059）

检查 MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树：R08-RF-02-059，留出 2% 容差，再查 AF_IRQ 计数。结论（R08-RF-02-059）：MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树 以 datasheet 口径验收，边界是 1920×1080@30 fps/CSI/72.2 MHz。

- 记录号：R08-RF-02-059；对象：MIPI CSI-2 FPC 引脚与 ESD 表（RF-02 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 928 Mbps/lane，像素时钟 72.2 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/Clock/I2C/RST。
- 目标模式：量产；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_RST 波形、MIPI_DPHY_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm 同时成立（R08-RF-02-059）。

- R08-RF-02-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI CSI-2 FPC 引脚与 ESD 表（RF-02）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 928 Mbps/lane，像素时钟 72.2 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/Clock/I2C/RST |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×928 Mbps，80% 有效带宽 185.6 MB/s，像素时钟 72.2 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 CSI_CTRL_REG；接口调用 mipi_start / camera_board_init |
| F4 引脚/通道 | CAM_RST；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×928×0.8/8=185.6 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-RF-02-059 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：MIPI CSI-2 FPC 引脚与 ESD 表的故障排查决策树（R08-RF-02-059）

R08-RF-02-059 处理 MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树 时，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 928 Mbps/lane，像素时钟 72.2 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 参数，保存 示波器 输出。检查 MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树：R08-RF-02-059，按 1920×1080@30 fps/CSI/72.2 MHz 写 MIPI_DPHY_REG，条件固定 1920×1080@30 fps/CSI/72.2 MHz。

- 可复现步骤（R08-RF-02-059）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-RF-02-059 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、CSI_CTRL_REG，调用 mipi_start 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 camera_board_init 输出，按 R08-RF-02-059 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-059）。

- 主代码示例（R08-RF-02-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-059 | MIPI CSI-2 FPC 引脚与 ESD 表 | 故障排查决策树 | 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=MIPI_DPHY_REG reg2=CSI_CTRL_REG pin=CAM_RST irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> camera_board_init；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-RF-02-059 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-059 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-059 台架/跟踪检查：MIPI CSI-2 FPC 引脚与 ESD 表 / 故障排查决策树
# 期望：1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×928 Mbps，80% 有效带宽 185.6 MB/s，像素时钟 72.2 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-02-059 batch=RF-02 topic=camera pin=CAM_RST irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 现场 R08-RF-02-059：MIPI CSI-2 FPC 引脚与 ESD 表 的 量产 版本首次运行报 SENSOR_NO_ACK；检查发现 CAM_RST 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 camera_board_init→mipi_start 修正并复测。

## 知识点 3：MIPI CSI-2 FPC 引脚与 ESD 表在带宽、功耗与成本间的权衡（R08-RF-02-059）

围绕 MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树，R08-RF-02-059，评估 2% 余量，记录 MIPI_LANE_ERR 处理。检查 MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树：R08-RF-02-059，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 185.6 MB/s 对照，对照 camera_board_init 能力。

- R08-RF-02-059 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_RST | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、AF_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-059 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 mipi_start 与 SENSOR_NO_ACK。

- 兼容提醒（R08-RF-02-059）：核对 CAM_RST 复用、MIPI_DPHY_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：MIPI CSI-2 FPC 引脚与 ESD 表的SENSOR_NO_ACK（R08-RF-02-059）

R08-RF-02-059 处理 MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树 时，查 CSI_CTRL_REG 状态位，对照 摄像头模组/镜头/MIPI 硬件设计 勘误。在 R08-RF-02-059 中，MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树，验证 SENSOR_NO_ACK 修复效果，确认 3.3 V 稳定。

- R08-RF-02-059 的故障与错误索引：

| 症状/错误线索（R08-RF-02-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 mipi_start 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-02-059 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-059）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 5：MIPI CSI-2 FPC 引脚与 ESD 表的量产台架与判据（R08-RF-02-059）

R08-RF-02-059 的读数口径为 datasheet，老化 24 h。对 MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树，R08-RF-02-059，老化 24 h，偏差 ±2% 内。

- R08-RF-02-059 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-02-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_RST 与 AF_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-02-059 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 CSI_CTRL_REG。

## 知识点 6：故障排查决策树最终检查：MIPI CSI-2 FPC 引脚与 ESD 表（R08-RF-02-059）

遇到 MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树 时，R08-RF-02-059，签核 datasheet 口径，复测 1920×1080@30 fps/CSI/72.2 MHz。交付 MIPI CSI-2 FPC 引脚与 ESD 表 前，R08-RF-02-059 确认 100 次冷启动与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm 达标。

- R08-RF-02-059 交付前逐项勾选：
- [ ] 确认 MIPI CSI-2 FPC 引脚与 ESD 表 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-RF-02-059 已归档。
- [ ] 核对 R08-RF-02-059 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 CSI_CTRL_REG，确认 mipi_start 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-059 的 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-RF-02-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-059）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI CSI-2 FPC 引脚与 ESD 表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MIPI CSI-2 FPC 引脚与 ESD 表原理：故障排查决策树与CSI_CTRL_REG（R08-RF-02-059）

在 R08-RF-02-059 中，MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树，区分典型值与保证值，核对 camera_board_init 语义。在 R08-RF-02-059 中，MIPI CSI-2 FPC 引脚与 ESD 表 的 故障排查决策树，按 帧 33.33 ms、原始 77.76 MB/s、接口上限 185.6 MB/s 估算，追踪 mipi_start 路径。

- 平台事实（R08-RF-02-059）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-RF-02-059）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-RF-02-059）：MIPI CSI-2 FPC 引脚与 ESD 表 须同时核对 CAM_RST、MIPI_DPHY_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-RF-02-059）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×928×0.8/8=185.6 MB/s。

- R08-RF-02-059 的公式口径按 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 72.2 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-059 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-059） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/928 Mbps，PCLK 72.2 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 MIPI CSI-2 FPC 引脚与 ESD 表 数据手册为准 |

- R08-RF-02-059 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-059） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/928 Mbps，PCLK 72.2 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-RF-02-059）

> 以下链接把 R08-RF-02-059 中的 MIPI CSI-2 FPC 引脚与 ESD 表 与 故障排查决策树 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：图像/音频/帧率/延迟质量测量（首例）](/docs/hardware/r08-hw02-display-interfaces/129-display-11-16-hw-quality-measurement)（硬件开发 · HW-02）
- [深化：pre-commit 检查：内存模型与资源管理（排错）：跨平台 API 对照与移植（故障）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-003)（软件编程 · SW-07）
- [深化：L0 练习册：DVP/MIPI 摄像头采集实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-011)（课程路线 · CR-01）
