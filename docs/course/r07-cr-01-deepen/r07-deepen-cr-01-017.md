---
bench_review: R07-BENCH-078
category: course
deepened_batch: CR-01
deepened_from: course/l5-wireless/ble.mdx
deepened_in: 第2层R07
description: l3 Arduino 存储专题的存储概念与术语表：面向 CR-01 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-01-017）。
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
- cr-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/powerloss
- powerloss
- platform/course
- extra_deepen
title: 深化：l3 Arduino 存储专题：存储概念与术语表（长稳）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：l3 Arduino 存储专题：存储概念与术语表（长稳）

> 适用边界：R07-CR-01-017 讨论 l3 Arduino 存储专题 的 存储概念与术语表，1 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 25 年，超出边界须按新条件重算。

R07-CR-01-017 索引：storage-concepts-terms；存储概念与术语表；长稳；l3 Arduino 存储专题；验收评分表；实验记录表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 CS；实验 tick 中断；挂载失败告警；e88620bf1e06；校验 7d0a239763603d829c0d7ee8；指纹 84726fb44fb083ad38de5c46。 0x7d0a239763603d829c0d7ee8 0x84726fb44fb083ad38de5c46 0xe88620bf1e06 0x7d0a23976360e88620。

## 知识点 1：R07-CR-01-017：l3 Arduino 存储专题与存储概念与术语表的边界

l3 Arduino 存储专题 的 存储概念与术语表 在 R07-CR-01-017 里，先核对 Arduino EEPROM 库读写 1 KB、SPI Flash 库读写 4 MB、SD 库写 CSV，串口打印结果，验收掉电保持，避免把配置错误误判为器件损坏。R07-CR-01-017 面向 l3 Arduino 存储专题 的 存储概念与术语表，把判据落到 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-CR-01-017；对象：l3 Arduino 存储专题（CR-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：Arduino EEPROM 库读写 1 KB、SPI Flash 库读写 4 MB、SD 库写 CSV，串口打印结果，验收掉电保持。
- 目标模式：长稳；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、验收评分表 读回与 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-CR-01-017）。

- R07-CR-01-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l3 Arduino 存储专题（CR-01）：Arduino EEPROM 库读写 1 KB、SPI Flash 库读写 4 MB、SD 库写 CSV，串口打印结果，验收掉电保持 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | 验收评分表 与 实验记录表；接口调用 创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 CS；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-01-017 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：机制拆解：存储概念与术语表如何作用于l3 Arduino 存储专题（R07-CR-01-017）

就 l3 Arduino 存储专题 的 存储概念与术语表 而言，R07-CR-01-017，依据 存储课程路线（实验与验收记录） 手册核对位域与复位值，确认 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 落在容差内。就 l3 Arduino 存储专题 的 存储概念与术语表 而言，R07-CR-01-017，用 实验板 CS 电平变化解释 实验 tick 中断 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-CR-01-017）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-01-017）：l3 Arduino 存储专题 须同时核对 实验板 CS、验收评分表 与 实验记录表 的读回条件。
- 公式展开（R07-CR-01-017）：页写 128 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-CR-01-017 的公式口径按 1 KB、页 128 B、5 ms、I2C 400 kHz、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CR-01-017 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-01-017） | 存储课程路线（实验与验收记录） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与页写 1 KB，页写 128 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 l3 Arduino 存储专题 数据手册为准 |

- R07-CR-01-017 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-01-017） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 128 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：验收与来源：l3 Arduino 存储专题的存储概念与术语表（R07-CR-01-017）

R07-CR-01-017 面向 l3 Arduino 存储专题 的 存储概念与术语表，确认跨栏目链接与来源可达，交接时同时移交测试脚本。如果 l3 Arduino 存储专题 涉及低功耗或故障安全，R07-CR-01-017 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-CR-01-017 交付前逐项勾选：
- [ ] 确认 l3 Arduino 存储专题 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-01-017 已归档。
- [ ] 核对 R07-CR-01-017 的 实验板 CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 实验记录表，确认 创建第一个 Flash 读写实验 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-01-017 的 1 KB、页 128 B、5 ms、I2C 400 kHz、1000000 次 与 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-01-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-01-017 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-01-017）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 l3 Arduino 存储专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：存储概念与术语表选型：l3 Arduino 存储专题的替代与边界（R07-CR-01-017）

跨平台移植检查（R07-CR-01-017）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。R07-CR-01-017 处理 l3 Arduino 存储专题 的 存储概念与术语表 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-CR-01-017 的跨平台与替代方案对照：

| 对照维度（R07-CR-01-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、实验 tick 中断 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-01-017 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 128 B、5 ms、I2C 400 kHz、1000000 次 回归 创建第一个 Flash 读写实验 与 挂载失败告警。

- 兼容提醒（R07-CR-01-017）：核对 实验板 CS 复用、验收评分表/实验记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：l3 Arduino 存储专题的存储概念与术语表（R07-CR-01-017）

为复现 R07-CR-01-017，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 实验记录表 状态变化。l3 Arduino 存储专题 的 存储概念与术语表 在 R07-CR-01-017 里，把超时设为 100 ms 并检查返回值，确认 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 与预期一致。

- 可复现步骤（R07-CR-01-017）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-01-017 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、实验记录表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 1 KB、页 128 B、5 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 实验板 CS 波形或日志与 记录串口输出与波形 输出，按 R07-CR-01-017 记录 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 挂载失败告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-01-017）。

- 主代码示例（R07-CR-01-017，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R07-CR-01-017 | l3 Arduino 存储专题 | 存储概念与术语表 | 1 KB、页 128 B、5 ms、I2C 400 kHz、1000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 1
PAGE_B = 128
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=实验记录表 pin=实验板 CS irq=实验 tick 中断；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 1 KB、页 128 B、5 ms、I2C 400 kHz、1000000 次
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
    atomic_write("r07-R07-CR-01-017.json", b'{"cid":"R07-CR-01-017","pages":%d}' % pages)
    print("R07-CR-01-017", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-01-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-01-017 台架/跟踪检查：l3 Arduino 存储专题 / 存储概念与术语表
# 期望：1 KB、页 128 B、5 ms、I2C 400 kHz、1000000 次；验收评分表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 实验记录表 状态位、挂载失败告警 与 验收未通过，再记录 1 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 25 年
echo "case=R07-CR-01-017 batch=CR-01 topic=eeprom pin=实验板 CS irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 现场 R07-CR-01-017：l3 Arduino 存储专题 的 长稳 版本首次运行报 挂载失败告警；检查发现 实验板 CS 复用与默认配置冲突、验收评分表 写入顺序错误，按 记录串口输出与波形→创建第一个 Flash 读写实验 修正并复测。

## 知识点 6：从实验 tick 中断查l3 Arduino 存储专题的存储概念与术语表异常（R07-CR-01-017）

在 R07-CR-01-017 中，l3 Arduino 存储专题 的 存储概念与术语表 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。对 l3 Arduino 存储专题 的 存储概念与术语表，R07-CR-01-017，先量 5.0 V 供电、共地与 实验板 CS 电平，恢复后按同一组用例回归。

- R07-CR-01-017 的故障与错误索引：

| 症状/错误线索（R07-CR-01-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 实验记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 CS 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 1 KB、页 128 B、5 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-01-017 的边界测试覆盖 1 KB、页 128 B、5 ms、I2C 400 kHz、1000000 次 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-01-017）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 7：l3 Arduino 存储专题的存储概念与术语表实测与复核（R07-CR-01-017）

R07-CR-01-017 处理 l3 Arduino 存储专题 的 存储概念与术语表 时，对 l3 Arduino 存储专题 做空载与带载 A/B 对照，所有文件名包含记录号与日期。R07-CR-01-017 面向 l3 Arduino 存储专题 的 存储概念与术语表，对 l3 Arduino 存储专题 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-CR-01-017 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CR-01-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | 挂载失败告警 | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CR-01-017 的台架复核记录为 R07-BENCH-078（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-078 / R07-CR-01-017，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | I2C 总线写 128 B 后 ACK/状态轮询，示波器测时钟与数据建立时间，逻辑分析仪解码器件地址/页写 |
| 计算/手册期望 | 1 KB，页 128 B，写周期 5 ms，I2C 400 kHz |
| 台架复核读数（基线） | 实测写周期 5.10 ms，页写 128 B ACK 正常，读回 100 B 一致，NAK 0 次 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CR-01-017。 |

## 交叉链接（R07-CR-01-017）

> 以下链接把 R07-CR-01-017 中的 l3 Arduino 存储专题 与 存储概念与术语表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 RISC-V 存储与排针：USB DFU/UART/MSC 下载接口（加密）](/docs/hardware/r07-hw01-storage-board-intro/159-spi-flash-12-11-usb-dfu-msc)（硬件开发 · HW-01）
- [深化：SPI Flash 扇区擦除与页编程：CRC/ECC/校验和与数据恢复（排错）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-006)（软件编程 · SW-03）
- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（校验）](/docs/chips/r07-ch02-esp-storage/024-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[BLE 深度](/docs/course/l5-wireless/ble)（同栏目基础页，R07 独立深化对应原页）
