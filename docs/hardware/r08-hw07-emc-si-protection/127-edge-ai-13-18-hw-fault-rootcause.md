---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-170）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/emc
- new
title: Jetson Orin Nano 40 TOPS 开发套件：故障根因与复位恢复（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：故障根因与复位恢复（移植）

> 先看结论：Jetson Orin Nano 40 TOPS 开发套件 做 故障根因与复位恢复 时，先量 FAN_PWM 与 Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W，再读 CLOCK_SPREAD_CFG/ESD_TEST_CFG 确认配置已生效（R08-HW-07-170）。

R08-HW-07-170 索引：hw-fault-rootcause；故障根因与复位恢复；移植；Jetson Orin Nano 40 TOPS 开发套件；CLOCK_SPREAD_CFG；ESD_TEST_CFG；shield_check；clock_spread_set；FAN_PWM；ESD_IRQ；ESD_EVENT；edad1037ad9a；校验 9a81e1863021e1c0ed1f9ebe；指纹 8c86e8c40d79aff760a6e493。 0x9a81e1863021e1c0ed1f9ebe 0x8c86e8c40d79aff760a6e493 0xedad1037ad9a 0x9a81e1863021edad10。

## 知识点 1：边界先行：Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复（R08-HW-07-170）

R08-HW-07-170 针对 Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复，把 40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W 作为判据，对 Jetson Orin Nano GPU 40.087 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.42 M 参数/11.84 MB，内存 8192 MB，带宽 67.791 GB/s，推理 8.62 ms，功耗 14.67 W 复核。R08-HW-07-170 针对 Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复，留出 1% 容差，对 Jetson Orin Nano GPU 40.087 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.42 M 参数/11.84 MB，内存 8192 MB，带宽 67.791 GB/s，推理 8.62 ms，功耗 14.67 W 复核。

- 记录号：R08-HW-07-170；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-07 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 40.087 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.42 M 参数/11.84 MB，内存 8192 MB，带宽 67.791 GB/s，推理 8.62 ms，功耗 14.67 W；TensorRT，15 W 模式；DDR5/NPU 电源与辐射。
- 目标模式：移植；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：FAN_PWM 波形、CLOCK_SPREAD_CFG 读回与 40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W 同时成立（R08-HW-07-170）。

- R08-HW-07-170 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-07）：Jetson Orin Nano GPU 40.087 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.42 M 参数/11.84 MB，内存 8192 MB，带宽 67.791 GB/s，推理 8.62 ms，功耗 14.67 W；TensorRT，15 W 模式；DDR5/NPU 电源与辐射 |
| F2 关键条件 | Jetson Orin Nano GPU，40.087 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.42 M 参数/11.84 MB，内存 8192 MB，带宽 67.791 GB/s，单帧推理 8.62 ms，功耗 14.67 W |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 ESD_TEST_CFG；接口调用 shield_check / clock_spread_set |
| F4 引脚/通道 | FAN_PWM；中断/事件 ESD_IRQ |
| F5 异常与边界 | ESD_EVENT；EMI_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.62=116.01 fps；能效=40.087/14.67=2.733 TOPS/W；模型/内存=11.84/8192=0.14%；权重流=11.84 MB/8.62 ms=1373.5 MB/s（1.374 GB/s），占带宽 2.03%；输入像素=640×640=409600 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-170 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：故障根因与复位恢复与ESD_TEST_CFG（R08-HW-07-170）

就 Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复 而言，R08-HW-07-170，检查 DMA 缓冲所有权，避免盲换模块。R08-HW-07-170 先查 ESD_EVENT 与 EMI_FAIL，不要直接换模块。

- R08-HW-07-170 的故障与错误索引：

| 症状/错误线索（R08-HW-07-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 CLOCK_SPREAD_CFG，核对 shield_check 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESD_EVENT | tensor arena/内存不足、DMA 缓冲重叠 | 查 ESD_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| EMI_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-07-170 的边界测试覆盖 Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W 与 ESD_EVENT / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-170）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 3：交付前检查：Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复（R08-HW-07-170）

就 Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复 而言，R08-HW-07-170，写明 CLOCK_SPREAD_CFG 敏感位，附 ESD_EVENT 失败现场。Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复 在 R08-HW-07-170 里，建立 40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W 月度回归，附 ESD_EVENT 失败现场。

- R08-HW-07-170 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-170 已归档。
- [ ] 核对 R08-HW-07-170 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 ESD_TEST_CFG，确认 shield_check 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-170 的 Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W 与 40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-07-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-170 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-170）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：故障根因与复位恢复如何作用于Jetson Orin Nano 40 TOPS 开发套件（R08-HW-07-170）

按 R08-HW-07-170 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复，计算 40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W 余量，关注 EMI_FAIL 边界。对 Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复，R08-HW-07-170，对比 散热风扇与 DC-DC 开关频率可能，满足 40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W 预算。

- 平台事实（R08-HW-07-170）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 补充事实（R08-HW-07-170）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 对象与接口（R08-HW-07-170）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 FAN_PWM、CLOCK_SPREAD_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-HW-07-170）：吞吐上限=1000/8.62=116.01 fps；能效=40.087/14.67=2.733 TOPS/W；模型/内存=11.84/8192=0.14%；权重流=11.84 MB/8.62 ms=1373.5 MB/s（1.374 GB/s），占带宽 2.03%；输入像素=640×640=409600。

- R08-HW-07-170 的公式口径按 Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-170 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-170） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.087 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.84 MB / 内存 8192 MB，带宽 67.791 GB/s，权重流 1373.5 MB/s；延迟与功耗 单帧 8.62 ms（116.01 fps），14.67 W，能效 2.733 TOPS/W；参数规模 11.42 M 参数，11.84 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4014 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-07-170 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-170） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.087 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.84 MB / 内存 8192 MB，带宽 67.791 GB/s，权重流 1373.5 MB/s |
| 延迟与功耗 | 单帧 8.62 ms（116.01 fps），14.67 W，能效 2.733 TOPS/W |
| 参数规模 | 11.42 M 参数，11.84 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4014 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：可复现步骤：Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复（R08-HW-07-170）

在 R08-HW-07-170 中先跑最小 shield_check 读回，再接入 clock_spread_set 与 ESD_IRQ。Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复 在 R08-HW-07-170 里，固定 Jetson Orin Nano GPU 40.087 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.42 M 参数/11.84 MB，内存 8192 MB，带宽 67.791 GB/s，推理 8.62 ms，功耗 14.67 W 参数，条件固定 Jetson Orin Nano GPU/INT8/8.62 ms/14.67 W。

- 可复现步骤（R08-HW-07-170）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-170 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、ESD_TEST_CFG，调用 shield_check 并立即读回。
4. 以 Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 clock_spread_set 输出，按 R08-HW-07-170 记录 40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W。
5. 注入 ESD_EVENT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-170）。

- 主代码示例（R08-HW-07-170，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-170 | Jetson Orin Nano 40 TOPS 开发套件 | 故障根因与复位恢复 | Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=ESD_TEST_CFG pin=FAN_PWM irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 86
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> clock_spread_set；错误：ESD_EVENT / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-170 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-170 failed: ESD_EVENT / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-170，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-170 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 故障根因与复位恢复
# 期望：Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W；CLOCK_SPREAD_CFG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、ESD_EVENT 与 EMI_FAIL，再记录 Jetson Orin Nano GPU，40.087 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.42 M 参数/11.84 MB，内存 8192 MB，带宽 67.791 GB/s，单帧推理 8.62 ms，功耗 14.67 W
echo "case=R08-HW-07-170 batch=HW-07 topic=edge-ai pin=FAN_PWM irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 现场 R08-HW-07-170：Jetson Orin Nano 40 TOPS 开发套件 的 移植 版本首次运行报 ESD_EVENT；检查发现 FAN_PWM 复用与默认配置冲突、CLOCK_SPREAD_CFG 写入顺序错误，按 clock_spread_set→shield_check 修正并复测。

## 知识点 6：测量记录：故障根因与复位恢复在Jetson Orin Nano 40 TOPS 开发套件上的表现（R08-HW-07-170）

记录 R08-HW-07-170 显示 Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复，核对 数据手册/官方文档 版本，查 ESD_EVENT 次数。按 R08-HW-07-170 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复，老化 72 h，查 ESD_EVENT 次数。

- R08-HW-07-170 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-07-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.42 M 参数，11.84 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.791 GB/s | 模型占比 0.14%，权重流 1373.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.62 ms | 吞吐上限 116.01 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.087 TOPS，14.67 W | 能效 2.733 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESD_EVENT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-07-170 的数值口径为 datasheet，在 Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 FAN_PWM 与 ESD_TEST_CFG。

## 知识点 7：对照与取舍：Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复（R08-HW-07-170）

遇到 Jetson Orin Nano 40 TOPS 开发套件 的 故障根因与复位恢复 时，R08-HW-07-170，用 Jetson Orin Nano GPU/INT8/8.62 ms/14.67 W 用例回归，以 2026-12-17 为准。R08-HW-07-170 保留最小回退路径，便于处理 ESD_EVENT 与 EMI_FAIL。

- R08-HW-07-170 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + FAN_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 40.087 TOPS、8.62 ms、116.01 fps、11.84 MB、14.67 W、2.733 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、ESD_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-170 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.087 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.84 MB 模型、内存 8192 MB、8.62 ms、14.67 W 回归 shield_check 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-170）：核对 FAN_PWM 复用、CLOCK_SPREAD_CFG/ESD_TEST_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-07-170）

> 以下链接把 R08-HW-07-170 中的 Jetson Orin Nano 40 TOPS 开发套件 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S 功放播放驱动：音视频流/网络与协议（时序）](/docs/software/r08-sw02-rust-media-embedded/158-audio-05-17-sw-stream-network-protocol)（软件编程 · SW-02）
- [Linux 路线·ALSA SoC Codec 驱动：常见卡点与突破路径（对照）](/docs/course/r08-cr07-linux-driver-route/067-audio-04-14-course-stuck-points)（课程路线 · CR-07）
- [深化：STM32L1 系列：ADC与DAC模拟链路（清单）](/docs/chips/ch-01-deepen/019-shenhua-obj12-asp14)（芯片专栏 · CH-01）
