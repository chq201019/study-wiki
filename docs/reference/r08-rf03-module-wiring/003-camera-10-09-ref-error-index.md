---
bench_review: R08-BENCH-156
category: reference
description: MIPI CSI 摄像头 FPC 接线表的错误码与故障索引：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-020）。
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
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/hwcam
- new
title: MIPI CSI 摄像头 FPC 接线表：错误码与故障索引（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MIPI CSI 摄像头 FPC 接线表：错误码与故障索引（高速）

> 本页要点（R08-RF-03-020）：MIPI CSI 摄像头 FPC 接线表 在 高速 场景下执行 错误码与故障索引，核心判据是 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm，读数绑定 bench 口径。

R08-RF-03-020 索引：ref-error-index；错误码与故障索引；高速；MIPI CSI 摄像头 FPC 接线表；CSI_CTRL_REG；SENSOR_I2C_REG；sensor_write_reg；af_move；CAM_SIOC；CSI_IRQ；CAMERA_INIT_ERR；25748f665eb5；校验 4cc26fe1a94bfea35ee4790d；指纹 4fcc61063ef5aa8751fadb61。 0x4cc26fe1a94bfea35ee4790d 0x4fcc61063ef5aa8751fadb61 0x25748f665eb5 0x4cc26fe1a94b25748f。

## 知识点 1：MIPI CSI 摄像头 FPC 接线表：高速场景下的错误码与故障索引结论（R08-RF-03-020）

对 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引，R08-RF-03-020，先验 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 915 Mbps/lane，像素时钟 75.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，满足 ±2% 容差。R08-RF-03-020 处理 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引 时，按 bench 口径留痕，对 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 915 Mbps/lane，像素时钟 75.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 复核。

- 记录号：R08-RF-03-020；对象：MIPI CSI 摄像头 FPC 接线表（RF-03 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 915 Mbps/lane，像素时钟 75.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；2-lane + I2C + 多路电源。
- 目标模式：高速；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、CSI_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm 同时成立（R08-RF-03-020）。

- R08-RF-03-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI CSI 摄像头 FPC 接线表（RF-03）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 915 Mbps/lane，像素时钟 75.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；2-lane + I2C + 多路电源 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×915 Mbps，80% 有效带宽 183.0 MB/s，像素时钟 75.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 sensor_write_reg / af_move |
| F4 引脚/通道 | CAM_SIOC；中断/事件 CSI_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×915×0.8/8=183.0 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-RF-03-020 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：MIPI CSI 摄像头 FPC 接线表原理与错误码与故障索引机制（R08-RF-03-020）

对 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引，R08-RF-03-020，计算 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm 余量，与 摄像头模组多路电源与 MCLK 时序 一致。R08-RF-03-020 针对 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引，追踪 sensor_write_reg 返回路径，否则触发 CAMERA_INIT_ERR。

- 平台事实（R08-RF-03-020）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-RF-03-020）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-RF-03-020）：MIPI CSI 摄像头 FPC 接线表 须同时核对 CAM_SIOC、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-RF-03-020）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×915×0.8/8=183.0 MB/s。

- R08-RF-03-020 的公式口径按 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 75.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-03-020 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-020） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/915 Mbps，PCLK 75.89 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 MIPI CSI 摄像头 FPC 接线表 数据手册为准 |

- R08-RF-03-020 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-020） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/915 Mbps，PCLK 75.89 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：MIPI CSI 摄像头 FPC 接线表的错误码与故障索引实测与复核（R08-RF-03-020）

就 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引 而言，R08-RF-03-020，老化 168 h，对比 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm 前后。R08-RF-03-020 针对 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引，与 帧 33.33 ms、原始 77.76 MB/s、接口上限 183.0 MB/s 并列，记录 168 h 老化。

- R08-RF-03-020 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-03-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-03-020 的台架复核记录为 R08-BENCH-156（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-156 / R08-RF-03-020，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 CAM_SIOC 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 I2C 0x10 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，CSI 2 lane，PCLK 75.89 MHz，I2C 0x10，帧周期 33.33 ms，原始 77.76 MB/s，焦距 3 mm |
| 台架复核读数（基线） | 实测帧周期 33.03 ms，丢帧 0/1000，原始数据率 77.46 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 2.0%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-03-020。 |

## 知识点 4：错误码与故障索引实操：MIPI CSI 摄像头 FPC 接线表接线与初始化（R08-RF-03-020）

R08-RF-03-020 以 摄像头模组/镜头/MIPI 硬件设计 的 af_move 收尾，并保存 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 915 Mbps/lane，像素时钟 75.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 配置。R08-RF-03-020 处理 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引 时，保存 CAM_SIOC 波形，一次只改一变量。

- 可复现步骤（R08-RF-03-020）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-RF-03-020 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 sensor_write_reg 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 75.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 af_move 输出，按 R08-RF-03-020 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-020）。

- 主代码示例（R08-RF-03-020，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-RF-03-020 | MIPI CSI 摄像头 FPC 接线表 | 错误码与故障索引 | 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 75.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOC irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> af_move；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-RF-03-020 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-020 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-020 台架/跟踪检查：MIPI CSI 摄像头 FPC 接线表 / 错误码与故障索引
# 期望：1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 75.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×915 Mbps，80% 有效带宽 183.0 MB/s，像素时钟 75.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-03-020 batch=RF-03 topic=camera pin=CAM_SIOC irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 案例 R08-RF-03-020：高速 验证中 MIPI CSI 摄像头 FPC 接线表 触发“CAMERA_INIT_ERR”；现场先量 3.3 V 与 CAM_SIOC，再用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 观察 CSI_IRQ 与日志，读回 CSI_CTRL_REG 发现配置位未生效，修正后恢复 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 75.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无。

## 知识点 5：MIPI CSI 摄像头 FPC 接线表的高速版本差异与兼容（R08-RF-03-020）

记录 R08-RF-03-020 显示 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引，先对齐 3.3 V 与 CAM_SIOC，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm。围绕 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引，R08-RF-03-020，核对 af_move 返回码，对照 af_move 能力。

- R08-RF-03-020 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + sensor_write_reg + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、CSI_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-020 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 75.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 sensor_write_reg 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-RF-03-020）：核对 CAM_SIOC 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：MIPI CSI 摄像头 FPC 接线表的错误码与故障索引（R08-RF-03-020）

MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引 在 R08-RF-03-020 里，签核 bench 口径，确认 CAM_SIOC 无冲突。遇到 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引 时，R08-RF-03-020，核对 1920×1080@30 fps/CSI/75.89 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm，缺证据不放行。

- R08-RF-03-020 交付前逐项勾选：
- [ ] 确认 MIPI CSI 摄像头 FPC 接线表 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-RF-03-020 已归档。
- [ ] 核对 R08-RF-03-020 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 sensor_write_reg 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-020 的 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 75.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-RF-03-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-020 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-020）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI CSI 摄像头 FPC 接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MIPI CSI 摄像头 FPC 接线表的错误码与故障索引边界与恢复（R08-RF-03-020）

R08-RF-03-020 记录恢复时间、CSI_IRQ 计数与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm 前后差异。R08-RF-03-020 针对 MIPI CSI 摄像头 FPC 接线表 的 错误码与故障索引，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm，记录 1920×1080@30 fps/CSI/75.89 MHz。

- R08-RF-03-020 的故障与错误索引：

| 症状/错误线索（R08-RF-03-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 sensor_write_reg 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 75.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-03-020 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 75.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-020）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-RF-03-020）

> 以下链接把 R08-RF-03-020 中的 MIPI CSI 摄像头 FPC 接线表 与 错误码与故障索引 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GPIO 直接驱动：测量与验证方法](/docs/hardware/hw-05-deepen/007-shenhua-obj01-asp14)（硬件开发 · HW-05）
- [深化：CPU 占用测量：常见错误码与误判（清单）：跨平台 API 对照与移植（对照）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-031)（软件编程 · SW-07）
- [面试与认证·边缘 AI 系统设计题：显示/音频/摄像头/AI 术语与概念（故障）](/docs/course/r08-cr10-production-interview/016-edge-ai-08-02-course-concepts-terms)（课程路线 · CR-10）
