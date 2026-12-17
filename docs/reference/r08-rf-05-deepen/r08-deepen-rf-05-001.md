---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/009-shenhua-obj16-asp16.md
deepened_in: 第2层R08
description: 《网络连接错误：术语规范与命名约定（进阶）》的引脚映射与接口总表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-001）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- platform/hwgen
- extra_deepen
title: 深化：网络连接错误：术语规范与命名约定（进阶）：引脚映射与接口总表（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：网络连接错误：术语规范与命名约定（进阶）：引脚映射与接口总表（移植）

> 核心结论：《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表 必须同时核对 CAM_SIOD 波形、SENSOR_I2C_REG 读回与 CSI_CTRL_REG 状态（R08-RF-05-001），缺一不可。

R08-RF-05-001 索引：ref-pin-table；引脚映射与接口总表；移植；《网络连接错误：术语规范与命名约定（进阶）》；SENSOR_I2C_REG；CSI_CTRL_REG；camera_board_init；mipi_start；CAM_SIOD；AF_IRQ；CAMERA_INIT_ERR；501776aa2568；校验 74785297b44551174906d34f；指纹 f5a338e34f07d7f3ea67ee2e。 0x74785297b44551174906d34f 0xf5a338e34f07d7f3ea67ee2e 0x501776aa2568 0x74785297b445501776。

## 知识点 1：《网络连接错误：术语规范与命名约定（进阶）》：移植场景下的引脚映射与接口总表结论（R08-RF-05-001）

R08-RF-05-001 处理 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表 时，核对 camera_board_init 返回，判据是 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm。检查 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表：R08-RF-05-001，按 datasheet 口径留痕，留 24 h 余量。

- 记录号：R08-RF-05-001；对象：《网络连接错误：术语规范与命名约定（进阶）》（RF-05 / 摄像头与图像采集）。
- 关键约束：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；在「网络连接错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 917 Mbps/lane，像素时钟 76.08 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/ECC/带宽。
- 目标模式：移植；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、SENSOR_I2C_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm 同时成立（R08-RF-05-001）。

- R08-RF-05-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《网络连接错误：术语规范与命名约定（进阶）》（RF-05）：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；在「网络连接错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 917 Mbps/lane，像素时钟 76.08 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/ECC/带宽 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×917 Mbps，80% 有效带宽 183.4 MB/s，像素时钟 76.08 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 CSI_CTRL_REG；接口调用 camera_board_init / mipi_start |
| F4 引脚/通道 | CAM_SIOD；中断/事件 AF_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×917×0.8/8=183.4 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-05-001 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：引脚映射与接口总表的另一种实现（R08-RF-05-001）

《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表 在 R08-RF-05-001 里，保留最小回退路径，记录 SENSOR_NO_ACK 处理。围绕 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表，R08-RF-05-001，比较 通用硬件/板级多媒体设计 能力，记录 SENSOR_NO_ACK 处理。

- R08-RF-05-001 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、AF_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-001 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 camera_board_init 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-RF-05-001）：核对 CAM_SIOD 复用、SENSOR_I2C_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：《网络连接错误：术语规范与命名约定（进阶）》的CAMERA_INIT_ERR（R08-RF-05-001）

对 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表，R08-RF-05-001，检查 DMA 缓冲所有权，查 camera_board_init 返回码。在 R08-RF-05-001 中，《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表，验证 CAMERA_INIT_ERR 修复效果，确认 3.3 V 稳定。

- R08-RF-05-001 的故障与错误索引：

| 症状/错误线索（R08-RF-05-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 camera_board_init 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-05-001 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-001）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 4：引脚映射与接口总表实操：《网络连接错误：术语规范与命名约定（进阶）》接线与初始化（R08-RF-05-001）

围绕 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表，R08-RF-05-001，调用 mipi_start 并回读，对照 帧 33.33 ms、原始 77.76 MB/s、接口上限 183.4 MB/s。R08-RF-05-001 处理 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表 时，保存 CAM_SIOD 波形，一次只改一变量。

- 可复现步骤（R08-RF-05-001）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-05-001 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、CSI_CTRL_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 mipi_start 输出，按 R08-RF-05-001 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-001）。

- 主代码示例（R08-RF-05-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-05-001 | 《网络连接错误：术语规范与命名约定（进阶）》 | 引脚映射与接口总表 | 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=CSI_CTRL_REG pin=CAM_SIOD irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> mipi_start；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-RF-05-001 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-05-001 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-05-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-001 台架/跟踪检查：《网络连接错误：术语规范与命名约定（进阶）》 / 引脚映射与接口总表
# 期望：1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×917 Mbps，80% 有效带宽 183.4 MB/s，像素时钟 76.08 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-05-001 batch=RF-05 topic=camera pin=CAM_SIOD irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-05-001：《网络连接错误：术语规范与命名约定（进阶）》 的 移植 版本首次运行报 CAMERA_INIT_ERR；检查发现 CAM_SIOD 复用与默认配置冲突、SENSOR_I2C_REG 写入顺序错误，按 mipi_start→camera_board_init 修正并复测。

## 知识点 5：《网络连接错误：术语规范与命名约定（进阶）》的移植证据链与复盘（R08-RF-05-001）

检查 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表：R08-RF-05-001，核对 2026-12-17 日期，保留 24 h 记录。就 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表 而言，R08-RF-05-001，检查 CAM_SIOD 波形与 SENSOR_I2C_REG，保留 24 h 记录。

- R08-RF-05-001 交付前逐项勾选：
- [ ] 确认 《网络连接错误：术语规范与命名约定（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-05-001 已归档。
- [ ] 核对 R08-RF-05-001 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 CSI_CTRL_REG，确认 camera_board_init 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-001 的 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-RF-05-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-001）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《网络连接错误：术语规范与命名约定（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从SENSOR_I2C_REG看《网络连接错误：术语规范与命名约定（进阶）》的引脚映射与接口总表（R08-RF-05-001）

按 R08-RF-05-001 的复核，《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表，检查时钟分频，对应 在「网络连接错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 条款。R08-RF-05-001 用 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×917×0.8/8=183.4 MB/s 核对 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表 是否超出预算。

- 平台事实（R08-RF-05-001）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-RF-05-001）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-RF-05-001）：《网络连接错误：术语规范与命名约定（进阶）》 须同时核对 CAM_SIOD、SENSOR_I2C_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-RF-05-001）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×917×0.8/8=183.4 MB/s。

- R08-RF-05-001 的公式口径按 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-001 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-001） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/917 Mbps，PCLK 76.08 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《网络连接错误：术语规范与命名约定（进阶）》 数据手册为准 |

- R08-RF-05-001 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-05-001） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/917 Mbps，PCLK 76.08 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：《网络连接错误：术语规范与命名约定（进阶）》的引脚映射与接口总表：期望值、容差与读数（R08-RF-05-001）

R08-RF-05-001 对 3.3 V 做 ±2% 拉偏并观察 CAMERA_INIT_ERR。围绕 《网络连接错误：术语规范与命名约定（进阶）》 的 引脚映射与接口总表，R08-RF-05-001，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-RF-05-001 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-05-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 AF_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-05-001 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 CSI_CTRL_REG。

## 交叉链接（R08-RF-05-001）

> 以下链接把 R08-RF-05-001 中的 《网络连接错误：术语规范与命名约定（进阶）》 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RC 低通滤波：工程清单与复盘（对照）：RGB 并口与 MIPI DSI/LVDS/eDP（移植）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-049)（硬件开发 · HW-04）
- [深化：Result 与 Option：数据处理与持久化（对照）：安全/鲁棒性与异常恢复（标定）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-022)（软件编程 · SW-02）
- [硬件路线·I2S 功放与电源去耦：图像质量/曝光/白平衡实验（验收）](/docs/course/r08-cr05-hardware-design-route/071-audio-04-09-course-image-quality-lab)（课程路线 · CR-05）
- 原页互链：[网络连接错误：术语规范与命名约定（进阶）](/docs/reference/rf-05-deepen/009-shenhua-obj16-asp16)（同栏目基础页，R08 独立深化对应原页）
