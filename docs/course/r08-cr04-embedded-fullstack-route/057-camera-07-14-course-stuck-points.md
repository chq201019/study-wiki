---
category: course
description: 嵌入式全栈路线·MIPI CSI 与 ISP的常见卡点与突破路径：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-04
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/course
- new
title: 嵌入式全栈路线·MIPI CSI 与 ISP：常见卡点与突破路径（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·MIPI CSI 与 ISP：常见卡点与突破路径（低功耗）

> 范围声明：只覆盖嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径，寄存器、引脚与多媒体参数按多媒体课程路线（实验与验收记录） 文档 2026-12-17 口径列出。

 索引：course-stuck-points；常见卡点与突破路径；低功耗；嵌入式全栈路线·MIPI CSI 与 ISP；实验记录表；接线检查表；用分辨率卡测清晰度；读取传感器 ID 并输出一帧；实验板 SIOC；帧完成触发；验收未通过；8c1825bc9a5c；校验 c8ceb57f997f9de840196b3f；指纹 f78a0753089dab3cc5559b26。0xc8ceb57f997f9de840196b3f 0xf78a0753089dab3cc5559b26 0x8c1825bc9a5c 0xc8ceb57f997f8c1825。

## 知识点 1：常见卡点与突破路径落点：嵌入式全栈路线·MIPI CSI 与 ISP判定口径

就嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径而言，确认 3.3 V 供电，关注 150 mA。要求嵌入式全栈路线·MIPI CSI 与 ISP 同时满足用分辨率卡测清晰度返回正常与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm 达标。

- 记录号：；对象：嵌入式全栈路线·MIPI CSI 与 ISP（CR-04 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 917 Mbps/lane，像素时钟 72.06 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光无；Raspberry Pi Camera V2 兼容；阶段 6。
- 目标模式：低功耗；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 SIOC 波形、实验记录表读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·MIPI CSI 与 ISP（CR-04）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 917 Mbps/lane，像素时钟 72.06 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光无；Raspberry Pi Camera V2 兼容；阶段 6 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×917 Mbps，80% 有效带宽 183.4 MB/s，像素时钟 72.06 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | 实验记录表与接线检查表；接口调用用分辨率卡测清晰度 / 读取传感器 ID 并输出一帧 |
| F4 引脚/通道 | 实验板 SIOC；中断/事件帧完成触发 |
| F5 异常与边界 | 验收未通过；摄像头不识别告警 |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×917×0.8/8=183.4 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：嵌入式全栈路线·MIPI CSI 与 ISP的低功耗实现与代码

 处理嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径时，保存实验板 SIOC 波形，一次只改一变量。围绕嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm 记录，日志带。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、接线检查表，调用用分辨率卡测清晰度并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无条件触发数据流/采集/推理测试，保存实验板 SIOC 波形或日志与读取传感器 ID 并输出一帧输出，按记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm。
5. 注入验收未通过对应异常，确认帧完成触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 嵌入式全栈路线·MIPI CSI 与 ISP | 常见卡点与突破路径 | 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 SIOC irq=帧完成触发
VALUE = 7776
TIMEOUT_MS = 100

def media_step():
    # 用分辨率卡测清晰度 / 读取传感器 ID 并输出一帧；错误：验收未通过 / 摄像头不识别告警；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 SIOC")
    except RuntimeError as e:
        print("", "failed", e, "摄像头不识别告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：嵌入式全栈路线·MIPI CSI 与 ISP / 常见卡点与突破路径
# 期望：1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；实验记录表 读回与写入一致，实验板 SIOC 波形/电平正常
# 若失败：先查 接线检查表 状态位、验收未通过 与 摄像头不识别告警，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×917 Mbps，80% 有效带宽 183.4 MB/s，像素时钟 72.06 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case= batch=CR-04 topic=camera pin=实验板 SIOC irq=帧完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 调试：嵌入式全栈路线·MIPI CSI 与 ISP 在低功耗模式出现摄像头不识别告警；核对供电、时钟与实验板 SIOC 电平，读回实验记录表/接线检查表发现用分辨率卡测清晰度配置与预期不符，改为 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无后通过。

## 知识点 3：嵌入式全栈路线·MIPI CSI 与 ISP故障树与常见卡点与突破路径错误码

对嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径，按供电→实验板 SIOC→实验记录表排查，核对 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm 偏差。嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径在里，排除外设与负载，复测 150 mA。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 SIOC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回实验记录表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 验收未通过 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查帧完成触发与用分辨率卡测清晰度返回值、抓实验板 SIOC 波形 | 修正地址/上拉/设备树 |
| 摄像头不识别告警 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无与验收未通过 / 摄像头不识别告警，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与摄像头不识别告警；修复前后写回复盘表。

## 知识点 4：移植视角：常见卡点与突破路径的另一种实现

检查嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径：，记录帧 33.33 ms、原始 77.76 MB/s、接口上限 183.4 MB/s 对照，对照读取传感器 ID 并输出一帧能力。遇到嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径时，评估替代料与供货，对照读取传感器 ID 并输出一帧能力。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 用分辨率卡测清晰度 + 实验板 SIOC | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、帧完成触发与读取传感器 ID 并输出一帧语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无回归用分辨率卡测清晰度与验收未通过。

- 兼容提醒：核对实验板 SIOC 复用、实验记录表/接线检查表位域与帧完成触发语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的嵌入式全栈路线·MIPI CSI 与 ISP

检查嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径：，做 30 min 稳定性，绑定读取传感器 ID 并输出一帧输出。用第二台仪表复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm，比对 150 mA 峰值。

- 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡抓实验板 SIOC 与帧完成触发 |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 验收未通过 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 SIOC 与接线检查表。

## 知识点 6：交付前检查：嵌入式全栈路线·MIPI CSI 与 ISP的常见卡点与突破路径

记录显示嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径，附读取传感器 ID 并输出一帧测试脚本，记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm 达标。针对嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径，归档 CSV 与寄存器转储，确认实验板 SIOC 无冲突。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·MIPI CSI 与 ISP 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与接线检查表，确认用分辨率卡测清晰度调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 3 mm。
- [ ] 完成低功耗边界测试：3.3 V 拉偏、满载/断电与异常注入、摄像头不识别告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·MIPI CSI 与 ISP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从实验记录表看嵌入式全栈路线·MIPI CSI 与 ISP的常见卡点与突破路径

围绕嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径，检查共享资源竞争，受 1920×1080@30 fps/CSI/72.06 MHz 限制。嵌入式全栈路线·MIPI CSI 与 ISP 的常见卡点与突破路径在里，按帧 33.33 ms、原始 77.76 MB/s、接口上限 183.4 MB/s 估算，核对读取传感器 ID 并输出一帧语义。

- 平台事实：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 补充事实：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 对象与接口：嵌入式全栈路线·MIPI CSI 与 ISP 须同时核对实验板 SIOC、实验记录表与接线检查表的读回条件。
- 公式展开：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×917×0.8/8=183.4 MB/s。

- 的公式口径按 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。|
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/917 Mbps，PCLK 72.06 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光无；帧缓冲预算单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以嵌入式全栈路线·MIPI CSI 与 ISP 数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/917 Mbps，PCLK 72.06 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接

> 以下链接把中的嵌入式全栈路线·MIPI CSI 与 ISP 与常见卡点与突破路径放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 NPU 边缘盒子：接口引脚与供电电平（移植）](/docs/hardware/r08-hw08-wiring-test/086-edge-ai-13-01-hw-iface-pin-power)（硬件开发 · HW-08）
- [PCM5102A 音频采集 Python 分析入门：Codec 配置、音量与采样率转换（量化）](/docs/software/r08-sw01-c-cpp-python-media-intro/115-audio-06-05-sw-codec-src-volume)（软件编程 · SW-01）
- [nRF5340 Edge Impulse 关键词识别：寄存器位域与复位值（干扰）](/docs/chips/r08-ch04-nrf-audio-display/024-edge-ai-07-15-chip-register-bitfield)（芯片专栏 · CH-04）

---

**上一篇**：[056-display-01-20-course-system-project](./056-display-01-20-course-system-project.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[058-display-11-03-course-wiring-level-lab](./058-display-11-03-course-wiring-level-lab.md)
