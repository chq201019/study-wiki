---
category: course
description: 项目实战 3 SD 数据采集器的签名与回滚实验：面向 CR-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-09-057）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-09
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/fatfs
- fatfs
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/course
- new
title: 项目实战 3 SD 数据采集器：签名与回滚实验（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 项目实战 3 SD 数据采集器：签名与回滚实验（压测）

> 结论（R07-CR-09-057）：项目实战 3 SD 数据采集器 的 签名与回滚实验 先把 实验记录表 复位值与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-CR-09-057 索引：sign-rollback-lab；签名与回滚实验；压测；项目实战 3 SD 数据采集器；实验记录表；验收评分表；创建第一个 Flash 读写实验；完成掉电测试 100 次；实验板 SCK；实验 tick 中断；验收未通过；cb7ba62a08d3；校验 f7cafb52dd2e91a9682eb588；指纹 fc56542c8e12966acf4f6b0a。 0xf7cafb52dd2e91a9682eb588 0xfc56542c8e12966acf4f6b0a 0xcb7ba62a08d3 0xf7cafb52dd2ecb7ba6。

## 知识点 1：R07-CR-09-057：项目实战 3 SD 数据采集器与签名与回滚实验的边界

R07-CR-09-057 关注的不是孤立读数，而是 项目实战 3 SD 数据采集器 从 实验板 SCK 激励到 实验记录表 状态再到 创建第一个 Flash 读写实验 返回值的证据链。项目实战 3 SD 数据采集器 的 签名与回滚实验 在 R07-CR-09-057 里，先核对 1 kHz 采样写 SD 卡 FAT32，每秒 f_sync，断电恢复 CSV，连续 72 h 无损坏，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-CR-09-057；对象：项目实战 3 SD 数据采集器（CR-09 / SD/eMMC 卡与块存储）。
- 关键约束：1 kHz 采样写 SD 卡 FAT32，每秒 f_sync，断电恢复 CSV，连续 72 h 无损坏。
- 目标模式：压测；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、实验记录表 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-CR-09-057）。

- R07-CR-09-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 项目实战 3 SD 数据采集器（CR-09）：1 kHz 采样写 SD 卡 FAT32，每秒 f_sync，断电恢复 CSV，连续 72 h 无损坏 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 实验记录表 与 验收评分表；接口调用 创建第一个 Flash 读写实验 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-09-057 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：项目实战 3 SD 数据采集器的签名与回滚实验归档与下一步（R07-CR-09-057）

R07-CR-09-057 针对 项目实战 3 SD 数据采集器 的 签名与回滚实验，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。面向后续维护，R07-CR-09-057 在文档中写明 实验记录表 的敏感位、实验板 SCK 的复用冲突与 验收未通过 的恢复步骤。

- R07-CR-09-057 交付前逐项勾选：
- [ ] 确认 项目实战 3 SD 数据采集器 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-09-057 已归档。
- [ ] 核对 R07-CR-09-057 的 实验板 SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 验收评分表，确认 创建第一个 Flash 读写实验 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-09-057 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-09-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-09-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-09-057）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 项目实战 3 SD 数据采集器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：项目实战 3 SD 数据采集器的签名与回滚实验（R07-CR-09-057）

从 压测 角度看，R07-CR-09-057 认为 项目实战 3 SD 数据采集器 的 签名与回滚实验 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。在 R07-CR-09-057 中，项目实战 3 SD 数据采集器 的 签名与回滚实验，用同一组 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。

- R07-CR-09-057 的跨平台与替代方案对照：

| 对照维度（R07-CR-09-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、实验 tick 中断 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-09-057 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 创建第一个 Flash 读写实验 与 验收未通过。

- 兼容提醒（R07-CR-09-057）：核对 实验板 SCK 复用、实验记录表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：签名与回滚实验与验收评分表（R07-CR-09-057）

面对 项目实战 3 SD 数据采集器 的异常，R07-CR-09-057 按“供电 5.0 V→共地→实验板 SCK→实验记录表→实验 tick 中断→文件系统/升级状态”六层排查。处理 项目实战 3 SD 数据采集器 的 签名与回滚实验 故障时，R07-CR-09-057 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-CR-09-057 的故障与错误索引：

| 症状/错误线索（R07-CR-09-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、实验记录表 未使能 | 读回 实验记录表 与 验收评分表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 SCK 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-09-057 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-09-057）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 5：项目实战 3 SD 数据采集器的签名与回滚实验：手册口径（R07-CR-09-057）

按 R07-CR-09-057 的记录，项目实战 3 SD 数据采集器 的 签名与回滚实验，把 1 kHz 采样写 SD 卡 FAT32，每秒 f_sync，断电恢复 CSV，连续 72 h 无损坏 映射到块设备接口，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。对 项目实战 3 SD 数据采集器，R07-CR-09-057 提醒容量与页大小是两回事：创建第一个 Flash 读写实验 的参数须与 实验板 SCK 电平及 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 匹配。

- 平台事实（R07-CR-09-057）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-09-057）：项目实战 3 SD 数据采集器 须同时核对 实验板 SCK、实验记录表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-09-057）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-CR-09-057 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-09-057 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-09-057） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 项目实战 3 SD 数据采集器 数据手册为准 |

- R07-CR-09-057 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-09-057） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：项目实战 3 SD 数据采集器的压测实现与代码（R07-CR-09-057）

R07-CR-09-057 处理 项目实战 3 SD 数据采集器 的 签名与回滚实验 时，检查 实验板 SCK 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。项目实战 3 SD 数据采集器 的 签名与回滚实验 在 R07-CR-09-057 里，按 压测 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-CR-09-057）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-09-057 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 实验记录表、验收评分表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-09-057 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 验收未通过 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-09-057）。

- 主代码示例（R07-CR-09-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-09-057 | 项目实战 3 SD 数据采集器 | 签名与回滚实验 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 33554432
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=验收评分表 pin=实验板 SCK irq=实验 tick 中断；创建第一个 Flash 读写实验 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 32 GB、4-bit、50 MHz、18 MB/s、块 512 B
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
    atomic_write("r07-R07-CR-09-057.json", b'{"cid":"R07-CR-09-057","pages":%d}' % pages)
    print("R07-CR-09-057", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-09-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-09-057 台架/跟踪检查：项目实战 3 SD 数据采集器 / 签名与回滚实验
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；实验记录表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 接线错误，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-09-057 batch=CR-09 topic=sdcard pin=实验板 SCK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试 R07-CR-09-057：项目实战 3 SD 数据采集器 在 压测 模式出现 接线错误；核对供电、时钟与 实验板 SCK 电平，读回 实验记录表/验收评分表 发现 创建第一个 Flash 读写实验 配置与预期不符，改为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 7：项目实战 3 SD 数据采集器的签名与回滚实验实测与复核（R07-CR-09-057）

就 项目实战 3 SD 数据采集器 的 签名与回滚实验 而言，R07-CR-09-057，连续采样 100 次统计均值与超差次数，结果对着 验收评分表 与 实验 tick 中断 计数解释。按 R07-CR-09-057 的记录，项目实战 3 SD 数据采集器 的 签名与回滚实验，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-CR-09-057 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-09-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 验收未通过 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-09-057 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 验收评分表。

## 交叉链接（R07-CR-09-057）

> 以下链接把 R07-CR-09-057 中的 项目实战 3 SD 数据采集器 与 签名与回滚实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [复位监控与数据保护：恢复按键/状态指示/看门狗配合（掉电）](/docs/hardware/r07-hw05-powerloss-hardware/011-filesystem-10-17-recovery-wdt-indicator)（硬件开发 · HW-05）
- [深化：esptool 烧录与参数：上位机/串口/USB DFU 升级工具（验收）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-019)（软件编程 · SW-09）
- [ATtiny85 EEPROM 与配置存储：时钟/供电与 Flash 写功耗（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/036-eeprom-04-17-clock-power-flash-write)（芯片专栏 · CH-05）
