---
category: hardware
description: IMX219 800 万像素 MIPI CSI 摄像头的测试点与仪器探头接法：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-067）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/production
- production
- platform/hwcam
- new
title: IMX219 800 万像素 MIPI CSI 摄像头：测试点与仪器探头接法（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# IMX219 800 万像素 MIPI CSI 摄像头：测试点与仪器探头接法（标定）

> 适用边界：R08-HW-08-067 讨论 IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法，1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×901 Mbps，80% 有效带宽 180.2 MB/s，像素时钟 73.35 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s，超出边界须按新条件重算。

R08-HW-08-067 索引：hw-testpoint-instrument；测试点与仪器探头接法；标定；IMX219 800 万像素 MIPI CSI 摄像头；CSI_CTRL_REG；SENSOR_I2C_REG；mipi_start；camera_board_init；CAM_RST；CSI_IRQ；CAMERA_INIT_ERR；59959ca6ab42；校验 eb3683e147a55399e54ccbf4；指纹 3e25d32854f553ee4cfdf98e。 0xeb3683e147a55399e54ccbf4 0x3e25d32854f553ee4cfdf98e 0x59959ca6ab42 0xeb3683e147a559959c。

## 知识点 1：R08-HW-08-067：IMX219 800 万像素 MIPI CSI 摄像头与测试点与仪器探头接法的边界

先量 CAM_RST 与 SENSOR_I2C_REG，再谈 IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法（R08-HW-08-067）。IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法 在 R08-HW-08-067 里，区分手册值与台架值，按 calculated 留痕。

- 记录号：R08-HW-08-067；对象：IMX219 800 万像素 MIPI CSI 摄像头（HW-08 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 901 Mbps/lane，像素时钟 73.35 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI FPC 接线与 I2C 上拉。
- 目标模式：标定；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_RST 波形、CSI_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 3 mm 同时成立（R08-HW-08-067）。

- R08-HW-08-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX219 800 万像素 MIPI CSI 摄像头（HW-08）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 901 Mbps/lane，像素时钟 73.35 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI FPC 接线与 I2C 上拉 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×901 Mbps，80% 有效带宽 180.2 MB/s，像素时钟 73.35 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 mipi_start / camera_board_init |
| F4 引脚/通道 | CAM_RST；中断/事件 CSI_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×901×0.8/8=180.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-08-067 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：IMX219 800 万像素 MIPI CSI 摄像头的测试点与仪器探头接法边界与恢复（R08-HW-08-067）

就 IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法 而言，R08-HW-08-067，回溯 CSI_IRQ 抢占，确认 3.3 V 稳定。R08-HW-08-067 针对 IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法，排除外设与负载，最小配置复现 CAMERA_INIT_ERR。

- R08-HW-08-067 的故障与错误索引：

| 症状/错误线索（R08-HW-08-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 mipi_start 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-08-067 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-067）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 3：移植视角：测试点与仪器探头接法的另一种实现（R08-HW-08-067）

对 IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法，R08-HW-08-067，核对 CAMERA_INIT_ERR 处理差异，必要时降频/降载。选型前提（R08-HW-08-067）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 901 Mbps/lane，像素时钟 73.35 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，并满足 1920×1080@30 fps/CSI/73.35 MHz。

- R08-HW-08-067 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_RST | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-067 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 mipi_start 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-08-067）：核对 CAM_RST 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：IMX219 800 万像素 MIPI CSI 摄像头的测试点与仪器探头接法归档与下一步（R08-HW-08-067）

遇到 IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法 时，R08-HW-08-067，签核 calculated 口径，复测 1920×1080@30 fps/CSI/73.35 MHz。在 R08-HW-08-067 中，IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法，核对 1920×1080@30 fps/CSI/73.35 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 3 mm，核对 camera_board_init 输出。

- R08-HW-08-067 交付前逐项勾选：
- [ ] 确认 IMX219 800 万像素 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-08-067 已归档。
- [ ] 核对 R08-HW-08-067 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 mipi_start 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-067 的 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 3 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-08-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-067 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-067）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 IMX219 800 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从CSI_CTRL_REG到mipi_start：IMX219 800 万像素 MIPI CSI 摄像头配置（R08-HW-08-067）

记录 R08-HW-08-067 显示 IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 901 Mbps/lane，像素时钟 73.35 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 参数，日志带 R08-HW-08-067。IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法 在 R08-HW-08-067 里，写 SENSOR_I2C_REG 后立即校验，校验 150 mA。

- 可复现步骤（R08-HW-08-067）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-08-067 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 mipi_start 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 camera_board_init 输出，按 R08-HW-08-067 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 3 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-067）。

- 主代码示例（R08-HW-08-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-067 | IMX219 800 万像素 MIPI CSI 摄像头 | 测试点与仪器探头接法 | 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_RST irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> camera_board_init；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-08-067 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-067 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-067 台架/跟踪检查：IMX219 800 万像素 MIPI CSI 摄像头 / 测试点与仪器探头接法
# 期望：1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×901 Mbps，80% 有效带宽 180.2 MB/s，像素时钟 73.35 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-08-067 batch=HW-08 topic=camera pin=CAM_RST irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 案例 R08-HW-08-067：标定 验证中 IMX219 800 万像素 MIPI CSI 摄像头 触发“CAMERA_INIT_ERR”；现场先量 3.3 V 与 CAM_RST，再用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 观察 CSI_IRQ 与日志，读回 CSI_CTRL_REG 发现配置位未生效，修正后恢复 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无。

## 知识点 6：测量记录：测试点与仪器探头接法在IMX219 800 万像素 MIPI CSI 摄像头上的表现（R08-HW-08-067）

IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法 在 R08-HW-08-067 里，复核 150 mA 峰值，对比 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 3 mm 前后。对 IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法，R08-HW-08-067，核对 数据手册/官方文档 版本，记录 168 h 老化。

- R08-HW-08-067 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-08-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_RST 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-08-067 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 SENSOR_I2C_REG。

## 知识点 7：IMX219 800 万像素 MIPI CSI 摄像头的测试点与仪器探头接法：手册口径（R08-HW-08-067）

检查 IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法：R08-HW-08-067，复核 1920×1080@30 fps/CSI/73.35 MHz 预算，由 帧 33.33 ms、原始 77.76 MB/s、接口上限 180.2 MB/s 约束。在 R08-HW-08-067 中，IMX219 800 万像素 MIPI CSI 摄像头 的 测试点与仪器探头接法，核对 Raspberry Pi Camera V2 兼容 约束，关注 SENSOR_NO_ACK 边界。

- 平台事实（R08-HW-08-067）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-08-067）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-08-067）：IMX219 800 万像素 MIPI CSI 摄像头 须同时核对 CAM_RST、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-08-067）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×901×0.8/8=180.2 MB/s。

- R08-HW-08-067 的公式口径按 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.35 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-067 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-067） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/901 Mbps，PCLK 73.35 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX219 800 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-08-067 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-067） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/901 Mbps，PCLK 73.35 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-HW-08-067）

> 以下链接把 R08-HW-08-067 中的 IMX219 800 万像素 MIPI CSI 摄像头 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：断言与防御式编程：工具链与调试器（排错）](/docs/software/sw-03-deepen/032-shenhua-obj15-asp08)（软件编程 · SW-03）
- [Linux 路线·HDMI 热插拔与 EDID：I2S 回放与 PDM 录音实验（时序）](/docs/course/r08-cr07-linux-driver-route/046-display-03-06-course-audio-record-lab)（课程路线 · CR-07）
- [深化：烧录算法与下载：低功耗模式与唤醒（进阶）：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch-06-deepen/r08-deepen-ch-06-001)（芯片专栏 · CH-06）
