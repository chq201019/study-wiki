---
category: course
description: 存储路线第 2 站 EEPROM/FRAM的验收标准与自测：面向 CR-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- course
- cr-04
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- platform/course
- new
title: 存储路线第 2 站 EEPROM/FRAM：验收标准与自测（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储路线第 2 站 EEPROM/FRAM：验收标准与自测（验收）

> 核心结论：存储路线第 2 站 EEPROM/FRAM 的验收标准与自测必须同时核对实验板 MISO 波形、接线检查表读回与实验记录表状态，缺一不可。

 索引：storage-acceptance-check；验收标准与自测；验收；存储路线第 2 站 EEPROM/FRAM；接线检查表；实验记录表；记录串口输出与波形；完成掉电测试 100 次；实验板 MISO；CS 下降沿触发；接线错误；22a2cb3255e6；校验 5cb698da8e3a6da1fda57ad6；指纹 aa21eb062416e33849b239d7。0x5cb698da8e3a6da1fda57ad6 0xaa21eb062416e33849b239d7 0x22a2cb3255e6 0x5cb698da8e3a22a2cb。

## 知识点 1：存储路线第 2 站 EEPROM/FRAM与验收标准与自测的边界

存储路线第 2 站 EEPROM/FRAM 的验收标准与自测在里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。对存储路线第 2 站 EEPROM/FRAM 做验收标准与自测时，要求记录对象型号、接线检查表复位值、实验板 MISO 外围电路与验收条件。

- 记录号：；对象：存储路线第 2 站 EEPROM/FRAM（CR-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验。
- 目标模式：验收；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、接线检查表读回与页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 2 站 EEPROM/FRAM（CR-04）：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000000000 次，保留 15 年 |
| F3 寄存器/配置 | 接线检查表与实验记录表；接口调用记录串口输出与波形 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：存储路线第 2 站 EEPROM/FRAM的验收标准与自测

就存储路线第 2 站 EEPROM/FRAM 的验收标准与自测而言，保留课程实验记录表 + 示波器/逻辑分析仪 + 开发板日志并导出原始读数，将结果写入验收记录与归档。为复现，建议把供电限流设到额定 1.2 倍，观察上电浪涌与实验记录表状态变化。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入接线检查表、实验记录表，调用记录串口输出与波形并立即读回。
4. 以 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次条件触发读写/挂载/升级测试，保存实验板 MISO 波形或日志与完成掉电测试 100 次输出，按记录页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次。
5. 注入接线错误对应异常，确认 CS 下降沿触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 存储路线第 2 站 EEPROM/FRAM | 验收标准与自测 | 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 8
PAGE_B = 256
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=实验记录表 pin=实验板 MISO irq=CS 下降沿触发；记录串口输出与波形 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 验收未通过；条件 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次
    if pages <= 0:
        raise OSError("接线错误")
    return pages, BLOCK_B

def atomic_write(path, payload):
    d = os.path.dirname(path) or "."
    with tempfile.NamedTemporaryFile(dir=d, delete=False) as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
        tmp = f.name
    os.replace(tmp, path)
    try:
        fd = os.open(d, os.O_RDONLY)
        os.fsync(fd)
        os.close(fd)
    except OSError:
        pass

def main():
    pages, block = storage_step()
    atomic_write("r07-.json", b'{"cid":"","pages":%d}' % pages)
    print("", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：存储路线第 2 站 EEPROM/FRAM / 验收标准与自测
# 期望：8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次；接线检查表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 实验记录表 状态位、接线错误 与 验收未通过，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000000000 次，保留 15 年
echo "case= batch=CR-04 topic=eeprom pin=实验板 MISO irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘：存储路线第 2 站 EEPROM/FRAM 在 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次下偶发失败，错误接线错误；日志对齐定位到实验记录表状态位未清，清理后重试 1 s 恢复。

## 知识点 3：存储路线第 2 站 EEPROM/FRAM的验收标准与自测：手册口径

 面向存储路线第 2 站 EEPROM/FRAM 的验收标准与自测，把记录串口输出与波形与完成掉电测试 100 次的调用顺序画成时序，确认页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次落在容差内。按的记录，存储路线第 2 站 EEPROM/FRAM 的验收标准与自测，用实验板 MISO 电平变化解释 CS 下降沿触发触发，把结论写进 F6 公式行与基线表。

- 平台事实：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口：存储路线第 2 站 EEPROM/FRAM 须同时核对实验板 MISO、接线检查表与实验记录表的读回条件。
- 公式展开：页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- 的公式口径按 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留耐久 100000000000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以存储路线第 2 站 EEPROM/FRAM 数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：存储路线第 2 站 EEPROM/FRAM的验收标准与自测数据表与误差

在中，存储路线第 2 站 EEPROM/FRAM 的验收标准与自测，同时记录实验板 MISO 波形与接线检查表读回，与基线表逐项核对后再签字。对存储路线第 2 站 EEPROM/FRAM 的验收标准与自测，对存储路线第 2 站 EEPROM/FRAM 做空载与带载 A/B 对照，结果对着实验记录表与 CS 下降沿触发计数解释。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | 接线错误 | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 datasheet，在 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 MISO 与实验记录表。

## 知识点 5：异常定位：存储路线第 2 站 EEPROM/FRAM的接线错误

在中，存储路线第 2 站 EEPROM/FRAM 的验收标准与自测，用记录串口输出与波形返回值与日志时间戳对齐，记录恢复时间与损失数据范围。针对存储路线第 2 站 EEPROM/FRAM 的验收标准与自测，先量 3.3 V 供电、共地与实验板 MISO 电平，将结论补进本页故障树。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、接线检查表未使能 | 读回接线检查表与实验记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发事件计数、实验板 MISO 波形与记录串口输出与波形返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次与接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常接线错误与验收未通过；修复前后写回复盘表。

## 知识点 6：验收标准与自测选型：存储路线第 2 站 EEPROM/FRAM的替代与边界

 处理存储路线第 2 站 EEPROM/FRAM 的验收标准与自测时，对齐两端的块大小、擦除粒度与启动模式，兼容接线错误的错误处理语义。处理存储路线第 2 站 EEPROM/FRAM 的验收标准与自测时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、CS 下降沿触发与完成掉电测试 100 次语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次回归记录串口输出与波形与接线错误。

- 兼容提醒：核对实验板 MISO 复用、接线检查表/实验记录表位域与 CS 下降沿触发语义，升级后按同一组用例重跑。

## 知识点 7：验收标准与自测最终检查：存储路线第 2 站 EEPROM/FRAM

维护窗口内复核存储路线第 2 站 EEPROM/FRAM 的验收标准与自测，建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。按的记录，存储路线第 2 站 EEPROM/FRAM 的验收标准与自测，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- 交付前逐项勾选：
- [ ] 确认存储路线第 2 站 EEPROM/FRAM 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与实验记录表，确认记录串口输出与波形调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000000000 次与页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次。
- [ ] 完成验收边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向存储路线第 2 站 EEPROM/FRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的存储路线第 2 站 EEPROM/FRAM 与验收标准与自测放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 本页学什么 · 启动流程全链](/docs/hardware/linux/boot-01)（硬件开发 · HW-04）
- [断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具（长稳）](/docs/software/r07-sw08-rtos-network-storage/086-ota-08-18-host-dfu-tool)（软件编程 · SW-08）
- [AVR/8051/MSP430 存储对比表：内部 Flash 映射与页/扇区（低功耗）](/docs/chips/r07-ch05-avr-8051-msp430-storage/006-eeprom-12-01-internal-flash-map)（芯片专栏 · CH-05）

---

**上一篇**：[存储路线第 7 站签名升级：接线与电平检查（校验）](./103-ota-07-04-wiring-level-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[存储路线第 8 站产线烧录：存储概念与术语表（排错）](./105-ota-08-02-storage-concepts-terms.md)
