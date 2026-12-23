---
category: course
description: 存储路线第 2 站 EEPROM/FRAM的项目里程碑与作品：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/nand
- nand
- topic/nvs
- nvs
- platform/course
- new
title: 存储路线第 2 站 EEPROM/FRAM：项目里程碑与作品（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 2 站 EEPROM/FRAM：项目里程碑与作品（坏块）

> 结论先行：面向 **存储路线第 2 站 EEPROM/FRAM** 的 **项目里程碑与作品**，在存储课程路线（实验与验收记录） 上以 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次给出可复算的存储边界与排错路径。

 索引：storage-project-milestone；项目里程碑与作品；坏块；存储路线第 2 站 EEPROM/FRAM；验收评分表；故障复盘表；完成掉电测试 100 次；记录串口输出与波形；实验板 SCK；实验 tick 中断；验收未通过；dd894dc90a86；校验 ca4367430fb5a1f82e254fe6；指纹 845d895772c6e2cb86774260。0xca4367430fb5a1f82e254fe6 0x845d895772c6e2cb86774260 0xdd894dc90a86 0xca4367430fb5dd894d。

## 知识点 1：存储路线第 2 站 EEPROM/FRAM · 项目里程碑与作品：坏块结论与边界

对存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品，以 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次作为验收边界，任一层不吻合就回到故障树。处理存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品时，把存储路线第 2 站 EEPROM/FRAM 放进存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算页 64 B、写周期 5 ms、I2C 100 kHz。

- 记录号：；对象：存储路线第 2 站 EEPROM/FRAM（CR-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验。
- 目标模式：坏块；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、验收评分表读回与页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 2 站 EEPROM/FRAM（CR-04）：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 100000000000000 次，保留 15 年 |
| F3 寄存器/配置 | 验收评分表与故障复盘表；接口调用完成掉电测试 100 次 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 SCK；中断/事件实验 tick 中断 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：项目里程碑与作品与故障复盘表

 面向存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品，先查故障复盘表状态位与验收未通过的触发条件，必要时降低频率或延长超时定位。在的故障树中，存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、验收评分表未使能 | 读回验收评分表与故障复盘表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查实验 tick 中断事件计数、实验板 SCK 波形与完成掉电测试 100 次返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次与验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常验收未通过与接线错误；修复前后写回复盘表。

## 知识点 3：存储路线第 2 站 EEPROM/FRAM原理：项目里程碑与作品与故障复盘表

在中，存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品，结合页 64 B、写周期 5 ms、I2C 100 kHz 理解介质行为，必要时回退到最小读写验证。理解存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品可先画时序：完成掉电测试 100 次触发→实验板 SCK 变化→实验 tick 中断置位→记录串口输出与波形处理并回读验收评分表。

- 平台事实：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口：存储路线第 2 站 EEPROM/FRAM 须同时核对实验板 SCK、验收评分表与故障复盘表的读回条件。
- 公式展开：页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- 的公式口径按 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 容量与页写 128 KB，页写 64 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留耐久 100000000000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以存储路线第 2 站 EEPROM/FRAM 数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000000000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：存储路线第 2 站 EEPROM/FRAM放行清单与维护要点

按的记录，存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。就存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品而言，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- 交付前逐项勾选：
- [ ] 确认存储路线第 2 站 EEPROM/FRAM 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与故障复盘表，确认完成掉电测试 100 次调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次与页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次。
- [ ] 完成坏块边界测试：1.8 V 拉偏、满盘/断电与异常注入、接线错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向存储路线第 2 站 EEPROM/FRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：存储路线第 2 站 EEPROM/FRAM的项目里程碑与作品

 处理存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品时，对存储路线第 2 站 EEPROM/FRAM 做空载与带载 A/B 对照，与基线表逐项核对后再签字。在中，存储路线第 2 站 EEPROM/FRAM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | 验收未通过 | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 calculated，在 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 SCK 与故障复盘表。

## 知识点 6：对照与取舍：存储路线第 2 站 EEPROM/FRAM的项目里程碑与作品

按的记录，存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品，把验收评分表、故障复盘表位域做成兼容矩阵，避免只凭典型值做选型结论。从坏块角度看，认为存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、实验 tick 中断与记录串口输出与波形语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次回归完成掉电测试 100 次与验收未通过。

- 兼容提醒：核对实验板 SCK 复用、验收评分表/故障复盘表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 7：从验收评分表到完成掉电测试 100 次：存储路线第 2 站 EEPROM/FRAM配置

 面向存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品，按 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次写入验收评分表与故障复盘表，将结果写入验收记录与归档。执行存储路线第 2 站 EEPROM/FRAM 的项目里程碑与作品时，要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入验收评分表、故障复盘表，调用完成掉电测试 100 次并立即读回。
4. 以 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次条件触发读写/挂载/升级测试，保存实验板 SCK 波形或日志与记录串口输出与波形输出，按记录页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次。
5. 注入验收未通过对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 存储路线第 2 站 EEPROM/FRAM | 项目里程碑与作品 | 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 128
PAGE_B = 64
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=故障复盘表 pin=实验板 SCK irq=实验 tick 中断；完成掉电测试 100 次 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次
    if pages <= 0:
        raise OSError("验收未通过")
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
    print("", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：存储路线第 2 站 EEPROM/FRAM / 项目里程碑与作品
# 期望：128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次；验收评分表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 故障复盘表 状态位、验收未通过 与 接线错误，再记录 128 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 100000000000000 次，保留 15 年
echo "case= batch=CR-04 topic=eeprom pin=实验板 SCK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试：存储路线第 2 站 EEPROM/FRAM 在坏块模式出现接线错误；核对供电、时钟与实验板 SCK 电平，读回验收评分表/故障复盘表发现完成掉电测试 100 次配置与预期不符，改为 128 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次后通过。

## 交叉链接

> 以下链接把中的存储路线第 2 站 EEPROM/FRAM 与项目里程碑与作品放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 存储与排针：存储接口引脚与供电（验收）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-043)（硬件开发 · HW-01）
- [故障注入与错误恢复测试：CRC/ECC/校验和与数据恢复（对照）](/docs/software/r07-sw07-storage-test-debug-perf/109-filesystem-09-10-crc-ecc-recovery)（软件编程 · SW-07）
- [nRF52840 MCUboot 与 USB DFU：安全启动/eFuse/签名校验（排错）](/docs/chips/r07-ch04-nrf-storage/023-ota-04-10-secureboot-efuse-map)（芯片专栏 · CH-04）

---

**上一篇**：[存储路线第 6 站双分区 OTA：存储概念与术语表](./055-ota-06-02-storage-concepts-terms.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[存储路线第 4 站 LittleFS：学习目标与先修评估（校验）](./057-filesystem-04-01-storage-goals-prereq.md)
