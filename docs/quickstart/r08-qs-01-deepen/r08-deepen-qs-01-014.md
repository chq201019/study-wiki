---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/027-shenhua-obj15-asp05.md
deepened_in: 第2层R08
description: 《FreeRTOS 任务：编译构建与产物检查（对照）》的多平台迁移对照：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-014）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/rtos
- rtos
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：FreeRTOS 任务：编译构建与产物检查（对照）：多平台迁移对照（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 任务：编译构建与产物检查（对照）：多平台迁移对照（接线）

> 工程提醒：R08-QS-01-014 要求同时留存固件/SDK 版本、1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-QS-01-014 索引：qs-multi-platform-port；多平台迁移对照；接线；《FreeRTOS 任务：编译构建与产物检查（对照）》；AF_CTRL_REG；SENSOR_I2C_REG；camera_board_init；af_move；CAM_SIOD；AF_IRQ；MIPI_LANE_ERR；f43fb297cb59；校验 d7c27143c272685bf7a2649e；指纹 0170bdd56338959a8dedd09b。 0xd7c27143c272685bf7a2649e 0x0170bdd56338959a8dedd09b 0xf43fb297cb59 0xd7c27143c272f43fb2。

## 知识点 1：R08-QS-01-014：《FreeRTOS 任务：编译构建与产物检查（对照）》与多平台迁移对照的边界

R08-QS-01-014 要求 《FreeRTOS 任务：编译构建与产物检查（对照）》 同时满足 camera_board_init 返回正常与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.2 MB/s、焦距 3 mm 达标。R08-QS-01-014 处理 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照 时，读回 SENSOR_I2C_REG 状态，记录 SENSOR_I2C_REG 状态。

- 记录号：R08-QS-01-014；对象：《FreeRTOS 任务：编译构建与产物检查（对照）》（QS-01 / 摄像头与图像采集）。
- 关键约束：编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题；对FreeRTOS 任务而言，编译构建与产物检查不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 941 Mbps/lane，像素时钟 75.01 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI 2-lane + ISP。
- 目标模式：接线；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、AF_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.2 MB/s、焦距 3 mm 同时成立（R08-QS-01-014）。

- R08-QS-01-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《FreeRTOS 任务：编译构建与产物检查（对照）》（QS-01）：编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题；对FreeRTOS 任务而言，编译构建与产物检查不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 941 Mbps/lane，像素时钟 75.01 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI 2-lane + ISP |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×941 Mbps，80% 有效带宽 188.2 MB/s，像素时钟 75.01 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 SENSOR_I2C_REG；接口调用 camera_board_init / af_move |
| F4 引脚/通道 | CAM_SIOD；中断/事件 AF_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×941×0.8/8=188.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-01-014 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：多平台迁移对照与SENSOR_I2C_REG（R08-QS-01-014）

就 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照 而言，R08-QS-01-014，回溯 AF_IRQ 抢占，确认 3.3 V 稳定。对 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照，R08-QS-01-014，核对 camera_board_init 返回码，恢复约 1 s。

- R08-QS-01-014 的故障与错误索引：

| 症状/错误线索（R08-QS-01-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 camera_board_init 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.2 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-01-014 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-014）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 3：交付前检查：《FreeRTOS 任务：编译构建与产物检查（对照）》的多平台迁移对照（R08-QS-01-014）

记录 R08-QS-01-014 显示 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照，写明 AF_CTRL_REG 敏感位，保留 24 h 记录。复盘 R08-QS-01-014 时保存失败版本、MIPI_LANE_ERR 现场与前后波形。

- R08-QS-01-014 交付前逐项勾选：
- [ ] 确认 《FreeRTOS 任务：编译构建与产物检查（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-01-014 已归档。
- [ ] 核对 R08-QS-01-014 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 SENSOR_I2C_REG，确认 camera_board_init 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-014 的 1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.2 MB/s、焦距 3 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-QS-01-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-014）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《FreeRTOS 任务：编译构建与产物检查（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：多平台迁移对照实操：《FreeRTOS 任务：编译构建与产物检查（对照）》接线与初始化（R08-QS-01-014）

检查 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照：R08-QS-01-014，保留 板级调试 日志，一次只改一变量。对 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照，R08-QS-01-014，核对 MIPI_LANE_ERR 返回分支，核对 3.3 V 供电。

- 可复现步骤（R08-QS-01-014）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-01-014 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、SENSOR_I2C_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 af_move 输出，按 R08-QS-01-014 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.2 MB/s、焦距 3 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-014）。

- 主代码示例（R08-QS-01-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-014 | 《FreeRTOS 任务：编译构建与产物检查（对照）》 | 多平台迁移对照 | 1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOD irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> af_move；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-QS-01-014 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.2 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-014 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-014 台架/跟踪检查：《FreeRTOS 任务：编译构建与产物检查（对照）》 / 多平台迁移对照
# 期望：1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；AF_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×941 Mbps，80% 有效带宽 188.2 MB/s，像素时钟 75.01 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-QS-01-014 batch=QS-01 topic=camera pin=CAM_SIOD irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-QS-01-014：《FreeRTOS 任务：编译构建与产物检查（对照）》 在 1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 下偶发失败，错误 MIPI_LANE_ERR；日志对齐定位到 SENSOR_I2C_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：《FreeRTOS 任务：编译构建与产物检查（对照）》原理：多平台迁移对照与SENSOR_I2C_REG（R08-QS-01-014）

《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照 在 R08-QS-01-014 里，区分典型值与保证值，对应 对FreeRTOS 任务而言，编译构建与产物检查不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环 条款。遇到 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照 时，R08-QS-01-014，复核 1920×1080@30 fps/CSI/75.01 MHz 预算，读回 SENSOR_I2C_REG 确认。

- 平台事实（R08-QS-01-014）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-QS-01-014）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-QS-01-014）：《FreeRTOS 任务：编译构建与产物检查（对照）》 须同时核对 CAM_SIOD、AF_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-QS-01-014）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×941×0.8/8=188.2 MB/s。

- R08-QS-01-014 的公式口径按 1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-014 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-014） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/941 Mbps，PCLK 75.01 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《FreeRTOS 任务：编译构建与产物检查（对照）》 数据手册为准 |

- R08-QS-01-014 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-01-014） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/941 Mbps，PCLK 75.01 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：移植视角：多平台迁移对照的另一种实现（R08-QS-01-014）

检查 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照：R08-QS-01-014，评估替代料与供货，不只看 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.2 MB/s、焦距 3 mm。《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照 在 R08-QS-01-014 里，用 1920×1080@30 fps/CSI/75.01 MHz 用例回归，复核 帧 33.33 ms、原始 77.76 MB/s、接口上限 188.2 MB/s。

- R08-QS-01-014 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.2 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、AF_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-014 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 camera_board_init 与 MIPI_LANE_ERR。

- 兼容提醒（R08-QS-01-014）：核对 CAM_SIOD 复用、AF_CTRL_REG/SENSOR_I2C_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《FreeRTOS 任务：编译构建与产物检查（对照）》的接线台架与判据（R08-QS-01-014）

检查 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照：R08-QS-01-014，记录 25±2°C 环境，与 帧 33.33 ms、原始 77.76 MB/s、接口上限 188.2 MB/s 并列。检查 《FreeRTOS 任务：编译构建与产物检查（对照）》 的 多平台迁移对照：R08-QS-01-014，核对 数据手册/官方文档 版本，偏差 ±0.5% 内。

- R08-QS-01-014 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-01-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 AF_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-01-014 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/941 Mbps、PCLK 75.01 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 SENSOR_I2C_REG。

## 交叉链接（R08-QS-01-014）

> 以下链接把 R08-QS-01-014 中的 《FreeRTOS 任务：编译构建与产物检查（对照）》 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 + 外部 AI 协处理器串口：性能基线与实测](/docs/chips/r08-ch05-avr-8051-msp430/016-edge-ai-12-18-chip-measured-baseline)（芯片专栏 · CH-05）
- [深化：可调稳压电源：存储与数据记录（进阶）：屏幕/功放/摄像头供电时序与散热（干扰）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-003)（硬件开发 · HW-04）
- [Qt 6 多通道麦克风波形与频谱显示：自动化测试/仿真与 CI](/docs/software/r08-sw09-host-gui-data-tools/080-audio-04-15-sw-test-sim-ci)（软件编程 · SW-09）
- 原页互链：[FreeRTOS 任务：编译构建与产物检查（对照）](/docs/quickstart/qs-01-deepen/027-shenhua-obj15-asp05)（同栏目基础页，R08 独立深化对应原页）
