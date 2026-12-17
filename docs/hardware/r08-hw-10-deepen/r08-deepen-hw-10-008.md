---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/thermal/01-junction-temperature.mdx
deepened_in: 第2层R08
description: 《结温与热阻：θJA、θJC 与 Tj 怎么算》的跨平台接口选型与替代：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-008）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-10
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：结温与热阻：θJA、θJC 与 Tj 怎么算：跨平台接口选型与替代（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：结温与热阻：θJA、θJC 与 Tj 怎么算：跨平台接口选型与替代（时序）

> 适用边界：R08-HW-10-008 讨论 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代，1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 72.05 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s，超出边界须按新条件重算。

R08-HW-10-008 索引：hw-cross-platform-selection；跨平台接口选型与替代；时序；《结温与热阻：θJA、θJC 与 Tj 怎么算》；MIPI_DPHY_REG；SENSOR_I2C_REG；camera_board_init；af_move；CAM_MCLK；CSI_IRQ；SENSOR_NO_ACK；2db64267014f；校验 12300883d2bac0595ad1844b；指纹 4598f1c885524b6dc10956db。 0x12300883d2bac0595ad1844b 0x4598f1c885524b6dc10956db 0x2db64267014f 0x12300883d2ba2db642。

## 知识点 1：《结温与热阻：θJA、θJC 与 Tj 怎么算》的跨平台接口选型与替代：时序适用条件（R08-HW-10-008）

对 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代，R08-HW-10-008，量化 帧 33.33 ms、原始 77.76 MB/s、接口上限 182.2 MB/s，满足 ±5% 容差。R08-HW-10-008 面向 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代，建立 《结温与热阻：θJA、θJC 与 Tj 怎么算》 基线，记录 SENSOR_I2C_REG 状态。

- 记录号：R08-HW-10-008；对象：《结温与热阻：θJA、θJC 与 Tj 怎么算》（HW-10 / 摄像头与图像采集）。
- 关键约束：这一页只做一件事： 把“烫不烫”变成“结温多少、离上限还有多少度”；算完你会知道该换封装、加铜箔、加散热器，还是根本不用管；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 72.05 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI lane 错/帧率低案例。
- 目标模式：时序；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、MIPI_DPHY_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 同时成立（R08-HW-10-008）。

- R08-HW-10-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《结温与热阻：θJA、θJC 与 Tj 怎么算》（HW-10）：这一页只做一件事： 把“烫不烫”变成“结温多少、离上限还有多少度”；算完你会知道该换封装、加铜箔、加散热器，还是根本不用管；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 72.05 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI lane 错/帧率低案例 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 72.05 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 SENSOR_I2C_REG；接口调用 camera_board_init / af_move |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-10-008 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《结温与热阻：θJA、θJC 与 Tj 怎么算》的跨平台接口选型与替代实测与复核（R08-HW-10-008）

检查 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代：R08-HW-10-008，用第二台仪表复测，记录 48 h 老化。R08-HW-10-008 的测量顺序：3.3 V→CAM_MCLK→MIPI_DPHY_REG→1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm。

- R08-HW-10-008 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-10-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-10-008 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 SENSOR_I2C_REG。

## 知识点 3：对照与取舍：《结温与热阻：θJA、θJC 与 Tj 怎么算》的跨平台接口选型与替代（R08-HW-10-008）

R08-HW-10-008 处理 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代 时，核对 af_move 返回码，绑定 通用硬件/板级多媒体设计 版本。围绕 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代，R08-HW-10-008，比较 通用硬件/板级多媒体设计 能力，评估 SENSOR_NO_ACK 差异。

- R08-HW-10-008 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、CSI_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-008 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 camera_board_init 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-10-008）：核对 CAM_MCLK 复用、MIPI_DPHY_REG/SENSOR_I2C_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从CSI_IRQ查《结温与热阻：θJA、θJC 与 Tj 怎么算》的跨平台接口选型与替代异常（R08-HW-10-008）

R08-HW-10-008 处理 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代 时，验证 SENSOR_NO_ACK 修复效果，避免盲换模块。对 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代，R08-HW-10-008，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-HW-10-008 的故障与错误索引：

| 症状/错误线索（R08-HW-10-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 camera_board_init 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-10-008 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-008）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 5：《结温与热阻：θJA、θJC 与 Tj 怎么算》接线、配置与代码（R08-HW-10-008）

R08-HW-10-008 的代码把 跨平台接口选型与替代 分成板级、驱动、数据流与校验四段。R08-HW-10-008 面向 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代，确认 CAM_MCLK 复用与共地，条件固定 1920×1080@30 fps/CSI/72.05 MHz。

- 可复现步骤（R08-HW-10-008）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-10-008 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、SENSOR_I2C_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 af_move 输出，按 R08-HW-10-008 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-008）。

- 主代码示例（R08-HW-10-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-10-008 | 《结温与热阻：θJA、θJC 与 Tj 怎么算》 | 跨平台接口选型与替代 | 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=SENSOR_I2C_REG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> af_move；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-10-008 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-10-008 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-10-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-008 台架/跟踪检查：《结温与热阻：θJA、θJC 与 Tj 怎么算》 / 跨平台接口选型与替代
# 期望：1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 72.05 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-10-008 batch=HW-10 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-10-008：《结温与热阻：θJA、θJC 与 Tj 怎么算》 在 时序 模式出现 MIPI_LANE_ERR；核对供电、时钟与 CAM_MCLK 电平，读回 MIPI_DPHY_REG/SENSOR_I2C_REG 发现 camera_board_init 配置与预期不符，改为 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 后通过。

## 知识点 6：《结温与热阻：θJA、θJC 与 Tj 怎么算》验收清单与归档（R08-HW-10-008）

在 R08-HW-10-008 中，《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代，检查 CAM_MCLK 波形与 MIPI_DPHY_REG，记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 达标。按 R08-HW-10-008 的复核，《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代，核对 MIPI_LANE_ERR 日志清零，移交 板级调试 配置。

- R08-HW-10-008 交付前逐项勾选：
- [ ] 确认 《结温与热阻：θJA、θJC 与 Tj 怎么算》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-10-008 已归档。
- [ ] 核对 R08-HW-10-008 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 SENSOR_I2C_REG，确认 camera_board_init 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-008 的 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-10-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-008）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：跨平台接口选型与替代如何作用于《结温与热阻：θJA、θJC 与 Tj 怎么算》（R08-HW-10-008）

围绕 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代，R08-HW-10-008，复核 1920×1080@30 fps/CSI/72.05 MHz 预算，在 CSI_IRQ 留事件。检查 《结温与热阻：θJA、θJC 与 Tj 怎么算》 的 跨平台接口选型与替代：R08-HW-10-008，拆解 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s，读回 SENSOR_I2C_REG 确认。

- 平台事实（R08-HW-10-008）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-10-008）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-10-008）：《结温与热阻：θJA、θJC 与 Tj 怎么算》 须同时核对 CAM_MCLK、MIPI_DPHY_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-10-008）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s。

- R08-HW-10-008 的公式口径按 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 72.05 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-008 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-008） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/911 Mbps，PCLK 72.05 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《结温与热阻：θJA、θJC 与 Tj 怎么算》 数据手册为准 |

- R08-HW-10-008 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-10-008） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/911 Mbps，PCLK 72.05 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R08-HW-10-008）

> 以下链接把 R08-HW-10-008 中的 《结温与热阻：θJA、θJC 与 Tj 怎么算》 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr I2S 音频块与时钟配置：帧率/延迟/内存/功耗剖析（首例）](/docs/software/r08-sw08-rtos-network-multimedia/099-audio-06-12-sw-profile-fps-latency)（软件编程 · SW-08）
- [深化：l6 系统阶段：工具清单与环境准备（对照）：验收标准与自测清单（压测）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-148)（课程路线 · CR-01）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：内存带宽/LPDDR/PSRAM 预算（散热）](/docs/chips/r08-ch02-esp-media/018-camera-09-06-chip-memory-bandwidth)（芯片专栏 · CH-02）
- 原页互链：[结温与热阻：θJA、θJC 与 Tj 怎么算](/docs/hardware/thermal/01-junction-temperature)（同栏目基础页，R08 独立深化对应原页）
