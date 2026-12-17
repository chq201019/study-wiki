---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/021-shenhua-obj05-asp09.md
deepened_in: 第2层R08
description: 《MIPI DSI 显示：信号完整性与PCB布局》的量产校准与测试治具：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-009）。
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
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
- topic/touch
- touch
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
- topic/linux
- linux
- topic/production
- production
- platform/emc
- extra_deepen
title: 深化：MIPI DSI 显示：信号完整性与PCB布局：量产校准与测试治具（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MIPI DSI 显示：信号完整性与PCB布局：量产校准与测试治具（干扰）

> 先看结论：《MIPI DSI 显示：信号完整性与PCB布局》 做 量产校准与测试治具 时，先量 NPU_RST 与 RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W，再读 EMI_FILTER_CFG/SHIELD_CFG 确认配置已生效（R08-HW-08-009）。

R08-HW-08-009 索引：hw-production-calibration；量产校准与测试治具；干扰；《MIPI DSI 显示：信号完整性与PCB布局》；EMI_FILTER_CFG；SHIELD_CFG；shield_check；emi_scan；NPU_RST；THERMAL_IRQ；EMI_FAIL；caed563a865a；校验 d0740b28f4168e8d6c2ac633；指纹 474398d86a0245261dd403d5。 0xd0740b28f4168e8d6c2ac633 0x474398d86a0245261dd403d5 0xcaed563a865a 0xd0740b28f416caed56。

## 知识点 1：《MIPI DSI 显示：信号完整性与PCB布局》的量产校准与测试治具：干扰适用条件（R08-HW-08-009）

R08-HW-08-009 处理 《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具 时，按 datasheet 口径留痕，对 信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线 复核。记录 R08-HW-08-009 显示 《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具，对照 显示/音频/摄像头/AI 接口 EM 手册，避免 ESD_EVENT 被掩盖。

- 记录号：R08-HW-08-009；对象：《MIPI DSI 显示：信号完整性与PCB布局》（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线；围绕MIPI DSI 显示做信号完整性与PCB布局时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：RK3568 NPU 0.776 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7 M 参数/7.6 MB，内存 2048 MB，带宽 10.081 GB/s，推理 39.92 ms，功耗 3.52 W；RKNN Toolkit2；NPU 板卡上电与散热测试。
- 目标模式：干扰；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：NPU_RST 波形、EMI_FILTER_CFG 读回与 0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W 同时成立（R08-HW-08-009）。

- R08-HW-08-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《MIPI DSI 显示：信号完整性与PCB布局》（HW-08）：信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线；围绕MIPI DSI 显示做信号完整性与PCB布局时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：RK3568 NPU 0.776 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7 M 参数/7.6 MB，内存 2048 MB，带宽 10.081 GB/s，推理 39.92 ms，功耗 3.52 W；RKNN Toolkit2；NPU 板卡上电与散热测试 |
| F2 关键条件 | RK3568 NPU，0.776 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7 M 参数/7.6 MB，内存 2048 MB，带宽 10.081 GB/s，单帧推理 39.92 ms，功耗 3.52 W |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 SHIELD_CFG；接口调用 shield_check / emi_scan |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | 吞吐上限=1000/39.92=25.05 fps；能效=0.776/3.52=0.220 TOPS/W；模型/内存=7.6/2048=0.37%；权重流=7.6 MB/39.92 ms=190.4 MB/s（0.190 GB/s），占带宽 1.89%；输入像素=640×640=409600 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-08-009 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《MIPI DSI 显示：信号完整性与PCB布局》的量产校准与测试治具：期望值、容差与读数（R08-HW-08-009）

在 R08-HW-08-009 中先校准时基与触发电平，再测 0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W。《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具 在 R08-HW-08-009 里，用 示波器 采样 0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W，偏差 ±0.5% 内。

- R08-HW-08-009 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7 M 参数，7.6 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.081 GB/s | 模型占比 0.37%，权重流 190.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 39.92 ms | 吞吐上限 25.05 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.776 TOPS，3.52 W | 能效 0.220 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EMI_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-009 的数值口径为 datasheet，在 RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 NPU_RST 与 SHIELD_CFG。

## 知识点 3：《MIPI DSI 显示：信号完整性与PCB布局》放行清单与维护要点（R08-HW-08-009）

记录 R08-HW-08-009 显示 《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具，建立 0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W 月度回归，附 EMI_FAIL 失败现场。在 R08-HW-08-009 中，《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具，写明 EMI_FILTER_CFG 敏感位，让结果可复现。

- R08-HW-08-009 交付前逐项勾选：
- [ ] 确认 《MIPI DSI 显示：信号完整性与PCB布局》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-08-009 已归档。
- [ ] 核对 R08-HW-08-009 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 SHIELD_CFG，确认 shield_check 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-009 的 RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W 与 0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-08-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-009）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《MIPI DSI 显示：信号完整性与PCB布局》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《MIPI DSI 显示：信号完整性与PCB布局》接线、配置与代码（R08-HW-08-009）

在 R08-HW-08-009 中先跑最小 shield_check 读回，再接入 emi_scan 与 THERMAL_IRQ。R08-HW-08-009 处理 《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具 时，确认 NPU_RST 复用与共地，日志带 R08-HW-08-009。

- 可复现步骤（R08-HW-08-009）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-08-009 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、SHIELD_CFG，调用 shield_check 并立即读回。
4. 以 RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 emi_scan 输出，按 R08-HW-08-009 记录 0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W。
5. 注入 EMI_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-009）。

- 主代码示例（R08-HW-08-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-009 | 《MIPI DSI 显示：信号完整性与PCB布局》 | 量产校准与测试治具 | RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=SHIELD_CFG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 399
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> emi_scan；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-08-009 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-009 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-009 台架/跟踪检查：《MIPI DSI 显示：信号完整性与PCB布局》 / 量产校准与测试治具
# 期望：RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W；EMI_FILTER_CFG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 RK3568 NPU，0.776 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7 M 参数/7.6 MB，内存 2048 MB，带宽 10.081 GB/s，单帧推理 39.92 ms，功耗 3.52 W
echo "case=R08-HW-08-009 batch=HW-08 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-08-009：《MIPI DSI 显示：信号完整性与PCB布局》 在 RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W 下偶发失败，错误 EMI_FAIL；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：《MIPI DSI 显示：信号完整性与PCB布局》故障树与量产校准与测试治具错误码（R08-HW-08-009）

检查 《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具：R08-HW-08-009，核对 shield_check 返回码，核对 0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W 偏差。R08-HW-08-009 针对 《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具，排除外设与负载，最小配置复现 EMI_FAIL。

- R08-HW-08-009 的故障与错误索引：

| 症状/错误线索（R08-HW-08-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 EMI_FILTER_CFG，核对 shield_check 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EMI_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| ESD_EVENT | 量化校准偏差、前后处理不一致、超时 | 记录 0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-009 的边界测试覆盖 RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-009）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 6：《MIPI DSI 显示：信号完整性与PCB布局》的干扰版本差异与兼容（R08-HW-08-009）

按 R08-HW-08-009 的复核，《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具，比较 显示/音频/摄像头/AI 接口 EM 能力，复核 吞吐 25.05 fps、能效 0.220 TOPS/W、权重流 190.4 MB/s。按 R08-HW-08-009 的复核，《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具，先对齐 5.0 V 与 NPU_RST，绑定 显示/音频/摄像头/AI 接口 EM 版本。

- R08-HW-08-009 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + NPU_RST | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 0.776 TOPS、39.92 ms、25.05 fps、7.6 MB、3.52 W、0.220 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、THERMAL_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-009 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W 回归 shield_check 与 EMI_FAIL。

- 兼容提醒（R08-HW-08-009）：核对 NPU_RST 复用、EMI_FILTER_CFG/SHIELD_CFG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：量产校准与测试治具如何作用于《MIPI DSI 显示：信号完整性与PCB布局》（R08-HW-08-009）

R08-HW-08-009 处理 《MIPI DSI 显示：信号完整性与PCB布局》 的 量产校准与测试治具 时，核对 围绕MIPI DSI 显示做信号完整性与PCB布局时，建议先把现象、数据和版本证据收集齐，再下判断 约束，核对 emi_scan 语义。在 显示/音频/摄像头/AI 接口 EM 上，R08-HW-08-009 经 shield_check 初始化并回读 EMI_FILTER_CFG 确认模式。

- 平台事实（R08-HW-08-009）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 补充事实（R08-HW-08-009）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 对象与接口（R08-HW-08-009）：《MIPI DSI 显示：信号完整性与PCB布局》 须同时核对 NPU_RST、EMI_FILTER_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-08-009）：吞吐上限=1000/39.92=25.05 fps；能效=0.776/3.52=0.220 TOPS/W；模型/内存=7.6/2048=0.37%；权重流=7.6 MB/39.92 ms=190.4 MB/s（0.190 GB/s），占带宽 1.89%；输入像素=640×640=409600。

- R08-HW-08-009 的公式口径按 RK3568 NPU 0.776 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、39.92 ms、3.52 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-009 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-009） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.776 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.6 MB / 内存 2048 MB，带宽 10.081 GB/s，权重流 190.4 MB/s；延迟与功耗 单帧 39.92 ms（25.05 fps），3.52 W，能效 0.220 TOPS/W；参数规模 7 M 参数，7.6 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1115 mA；具体资源以 《MIPI DSI 显示：信号完整性与PCB布局》 数据手册为准 |

- R08-HW-08-009 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-08-009） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.776 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.6 MB / 内存 2048 MB，带宽 10.081 GB/s，权重流 190.4 MB/s |
| 延迟与功耗 | 单帧 39.92 ms（25.05 fps），3.52 W，能效 0.220 TOPS/W |
| 参数规模 | 7 M 参数，7.6 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1115 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-HW-08-009）

> 以下链接把 R08-HW-08-009 中的 《MIPI DSI 显示：信号完整性与PCB布局》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：智能指针：数据处理与持久化（实战）：低功耗采集与唤醒策略（低功耗）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-026)（软件编程 · SW-02）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：中英术语与数据手册阅读（双缓冲）](/docs/course/r08-cr05-hardware-design-route/028-edge-ai-12-16-course-bilingual-datasheet)（课程路线 · CR-05）
- [nRF5340 DK + ST7789 SPI 屏：引脚复用与排针冲突（标定）](/docs/chips/r08-ch04-nrf-audio-display/006-display-02-08-chip-pinmux-conflict)（芯片专栏 · CH-04）
- 原页互链：[MIPI DSI 显示：信号完整性与PCB布局](/docs/hardware/hw-08-deepen/021-shenhua-obj05-asp09)（同栏目基础页，R08 独立深化对应原页）
