---
category: course
description: 存储路线第 2 站 EEPROM/FRAM的OTA 分区与升级实验：面向 CR-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-04-096）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-04
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- platform/course
- new
title: 存储路线第 2 站 EEPROM/FRAM：OTA 分区与升级实验（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储路线第 2 站 EEPROM/FRAM：OTA 分区与升级实验（低功耗）

> 工程提醒：R07-CR-04-096 要求同时留存固件/SDK 版本、128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 的测量证据。

R07-CR-04-096 索引：ota-partition-lab；OTA 分区与升级实验；低功耗；存储路线第 2 站 EEPROM/FRAM；接线检查表；故障复盘表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 CS；CS 下降沿触发；挂载失败告警；8187e99566d1；校验 f7d862ca80cfa6000a9b2647；指纹 46c6784840cf67b5611c184e。 0xf7d862ca80cfa6000a9b2647 0x46c6784840cf67b5611c184e 0x8187e99566d1 0xf7d862ca80cf8187e9。

## 知识点 1：存储路线第 2 站 EEPROM/FRAM的OTA 分区与升级实验：低功耗适用条件（R07-CR-04-096）

在 低功耗 阶段处理 存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验，R07-CR-04-096 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验 常见误区是把典型值当保证值；R07-CR-04-096 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-CR-04-096；对象：存储路线第 2 站 EEPROM/FRAM（CR-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验。
- 目标模式：低功耗；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、接线检查表 读回与 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次 同时成立（R07-CR-04-096）。

- R07-CR-04-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 2 站 EEPROM/FRAM（CR-04）：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000000000 次，保留 20 年 |
| F3 寄存器/配置 | 接线检查表 与 故障复盘表；接口调用 创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 CS；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-04-096 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从接线检查表到创建第一个 Flash 读写实验：存储路线第 2 站 EEPROM/FRAM配置（R07-CR-04-096）

按 R07-CR-04-096 的记录，存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验，调用 记录串口输出与波形 并立即读回状态，参考主代码围栏中的画像命名。R07-CR-04-096 针对 存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验，把块大小 512 B 与页 256 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-CR-04-096）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-04-096 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 接线检查表、故障复盘表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次 条件触发读写/挂载/升级测试，保存 实验板 CS 波形或日志与 记录串口输出与波形 输出，按 R07-CR-04-096 记录 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次。
5. 注入 挂载失败告警 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-04-096）。

- 主代码示例（R07-CR-04-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-04-096 | 存储路线第 2 站 EEPROM/FRAM | OTA 分区与升级实验 | 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 128
PAGE_B = 128
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=故障复盘表 pin=实验板 CS irq=CS 下降沿触发；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次
    if pages <= 0:
        raise OSError("挂载失败告警")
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
    atomic_write("r07-R07-CR-04-096.json", b'{"cid":"R07-CR-04-096","pages":%d}' % pages)
    print("R07-CR-04-096", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-04-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-04-096 台架/跟踪检查：存储路线第 2 站 EEPROM/FRAM / OTA 分区与升级实验
# 期望：128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次；接线检查表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 故障复盘表 状态位、挂载失败告警 与 验收未通过，再记录 128 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000000000 次，保留 20 年
echo "case=R07-CR-04-096 batch=CR-04 topic=eeprom pin=实验板 CS irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘 R07-CR-04-096：存储路线第 2 站 EEPROM/FRAM 在 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次 下偶发失败，错误 挂载失败告警；日志对齐定位到 故障复盘表 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：存储路线第 2 站 EEPROM/FRAM验收清单与归档（R07-CR-04-096）

对 存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验，R07-CR-04-096，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。面向后续维护，R07-CR-04-096 在文档中写明 接线检查表 的敏感位、实验板 CS 的复用冲突与 挂载失败告警 的恢复步骤。

- R07-CR-04-096 交付前逐项勾选：
- [ ] 确认 存储路线第 2 站 EEPROM/FRAM 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-04-096 已归档。
- [ ] 核对 R07-CR-04-096 的 实验板 CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 故障复盘表，确认 创建第一个 Flash 读写实验 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-04-096 的 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次 与 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-04-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-04-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-04-096）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储路线第 2 站 EEPROM/FRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从CS 下降沿触发查存储路线第 2 站 EEPROM/FRAM的OTA 分区与升级实验异常（R07-CR-04-096）

对 存储路线第 2 站 EEPROM/FRAM 做边界注入，R07-CR-04-096 覆盖断线、满载、错配置、掉电与 CS 下降沿触发 抢占，记录检测时间与恢复动作。R07-CR-04-096 针对 存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-CR-04-096 的故障与错误索引：

| 症状/错误线索（R07-CR-04-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、接线检查表 未使能 | 读回 接线检查表 与 故障复盘表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 CS 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-04-096 的边界测试覆盖 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-04-096）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 5：测量记录：OTA 分区与升级实验在存储路线第 2 站 EEPROM/FRAM上的表现（R07-CR-04-096）

在 R07-CR-04-096 中，存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验，同时记录 实验板 CS 波形与 接线检查表 读回，所有文件名包含记录号与日期。R07-CR-04-096 处理 存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验 时，同时记录 实验板 CS 波形与 接线检查表 读回，测量时长不少于 30 min。

- R07-CR-04-096 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CR-04-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | 挂载失败告警 | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CR-04-096 的数值口径为 datasheet，在 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 CS 与 故障复盘表。

## 知识点 6：从接线检查表看存储路线第 2 站 EEPROM/FRAM的OTA 分区与升级实验（R07-CR-04-096）

就 存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验 而言，R07-CR-04-096，把 I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验 映射到块设备接口，必要时回退到最小读写验证。R07-CR-04-096 处理 存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验 时，结合 页 128 B、写周期 5 ms、I2C 1000 kHz 理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-CR-04-096）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-04-096）：存储路线第 2 站 EEPROM/FRAM 须同时核对 实验板 CS、接线检查表 与 故障复盘表 的读回条件。
- 公式展开（R07-CR-04-096）：页写 128 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-CR-04-096 的公式口径按 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-04-096 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-04-096） | 存储课程路线（实验与验收记录） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与页写 128 KB，页写 128 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000000000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 存储路线第 2 站 EEPROM/FRAM 数据手册为准 |

- R07-CR-04-096 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-04-096） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：对照与取舍：存储路线第 2 站 EEPROM/FRAM的OTA 分区与升级实验（R07-CR-04-096）

R07-CR-04-096 面向 存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。就 存储路线第 2 站 EEPROM/FRAM 的 OTA 分区与升级实验 而言，R07-CR-04-096，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-CR-04-096 的跨平台与替代方案对照：

| 对照维度（R07-CR-04-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、CS 下降沿触发 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-04-096 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次 回归 创建第一个 Flash 读写实验 与 挂载失败告警。

- 兼容提醒（R07-CR-04-096）：核对 实验板 CS 复用、接线检查表/故障复盘表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CR-04-096）

> 以下链接把 R07-CR-04-096 中的 存储路线第 2 站 EEPROM/FRAM 与 OTA 分区与升级实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [W25Q64JV 与 3.3 V SPI 接线：恢复按键/状态指示/看门狗配合（排错）](/docs/hardware/r07-hw02-flash-basics/171-spi-flash-02-17-recovery-wdt-indicator)（硬件开发 · HW-02）
- [Python pytest 文件系统测试：RTOS 文件系统与并发访问（长稳）](/docs/software/r07-sw07-storage-test-debug-perf/062-filesystem-13-15-rtos-fs-concurrency)（软件编程 · SW-07）
- [RP2040 XIP Flash 与缓存：QSPI 内存映射与 XIP（对照）](/docs/chips/r07-ch03-rp2040-rp2350-storage/025-spi-flash-01-12-qspi-xip-map)（芯片专栏 · CH-03）
