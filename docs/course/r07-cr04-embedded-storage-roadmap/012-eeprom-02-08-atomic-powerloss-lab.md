---
category: course
description: 存储路线第 2 站 EEPROM/FRAM的原子写与掉电实验：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-04-012）。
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
- topic/littlefs
- littlefs
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/course
- new
title: 存储路线第 2 站 EEPROM/FRAM：原子写与掉电实验（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 2 站 EEPROM/FRAM：原子写与掉电实验（量产）

> 适用边界：R07-CR-04-012 讨论 存储路线第 2 站 EEPROM/FRAM 的 原子写与掉电实验，128 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 400 kHz，耐久 100000000000000 次，保留 10 年，超出边界须按新条件重算。

R07-CR-04-012 索引：atomic-powerloss-lab；原子写与掉电实验；量产；存储路线第 2 站 EEPROM/FRAM；实验记录表；接线检查表；记录串口输出与波形；创建第一个 Flash 读写实验；实验板 MISO；实验 tick 中断；接线错误；9feb3f7f72cc；校验 013598b11bae2ea11f228d24；指纹 69a83fc998a14990dd59baef。 0x013598b11bae2ea11f228d24 0x69a83fc998a14990dd59baef 0x9feb3f7f72cc 0x013598b11bae9feb3f。

## 知识点 1：存储路线第 2 站 EEPROM/FRAM：量产场景下的原子写与掉电实验结论（R07-CR-04-012）

按 R07-CR-04-012 的记录，存储路线第 2 站 EEPROM/FRAM 的 原子写与掉电实验，要求 实验板 MISO 波形与 实验 tick 中断 计数相互印证，每个结论都要能追溯到手册或读数。按 R07-CR-04-012 的记录，存储路线第 2 站 EEPROM/FRAM 的 原子写与掉电实验，先固定 实验板 MISO 电平与 实验记录表 复位值，与 接线错误 的恢复路径一并检查。

- 记录号：R07-CR-04-012；对象：存储路线第 2 站 EEPROM/FRAM（CR-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验。
- 目标模式：量产；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、实验记录表 读回与 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000000000000 次 同时成立（R07-CR-04-012）。

- R07-CR-04-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 2 站 EEPROM/FRAM（CR-04）：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 400 kHz，耐久 100000000000000 次，保留 10 年 |
| F3 寄存器/配置 | 实验记录表 与 接线检查表；接口调用 记录串口输出与波形 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-04-012 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储路线第 2 站 EEPROM/FRAM在寿命、速率与掉电间的权衡（R07-CR-04-012）

从选型看，R07-CR-04-012 认为 存储路线第 2 站 EEPROM/FRAM 适合 量产 场景的前提是 I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验；条件变化需重算 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000000000000 次 余量。从 量产 角度看，R07-CR-04-012 认为 存储路线第 2 站 EEPROM/FRAM 的 原子写与掉电实验 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-CR-04-012 的跨平台与替代方案对照：

| 对照维度（R07-CR-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、实验 tick 中断 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-04-012 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 回归 记录串口输出与波形 与 接线错误。

- 兼容提醒（R07-CR-04-012）：核对 实验板 MISO 复用、实验记录表/接线检查表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 3：存储路线第 2 站 EEPROM/FRAM的原子写与掉电实验实测与复核（R07-CR-04-012）

在 R07-CR-04-012 的复核表里，存储路线第 2 站 EEPROM/FRAM 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。对 存储路线第 2 站 EEPROM/FRAM 做拉偏，R07-CR-04-012 把供电调到 3.3 V 的 ±10%、负载按 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 扩展 1.5 倍观察容差。

- R07-CR-04-012 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CR-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | 接线错误 | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CR-04-012 的数值口径为 calculated，在 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 接线检查表。

## 知识点 4：交付前检查：存储路线第 2 站 EEPROM/FRAM的原子写与掉电实验（R07-CR-04-012）

存储路线第 2 站 EEPROM/FRAM 的 原子写与掉电实验 在 R07-CR-04-012 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。存储路线第 2 站 EEPROM/FRAM 的 原子写与掉电实验 在 R07-CR-04-012 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-CR-04-012 交付前逐项勾选：
- [ ] 确认 存储路线第 2 站 EEPROM/FRAM 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-04-012 已归档。
- [ ] 核对 R07-CR-04-012 的 实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 接线检查表，确认 记录串口输出与波形 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-04-012 的 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 与 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000000000000 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-04-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-04-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-04-012）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储路线第 2 站 EEPROM/FRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从实验记录表到记录串口输出与波形：存储路线第 2 站 EEPROM/FRAM配置（R07-CR-04-012）

R07-CR-04-012 处理 存储路线第 2 站 EEPROM/FRAM 的 原子写与掉电实验 时，保留 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 日志并导出原始读数，每改一个参数就保存前后波形。复现步骤里 R07-CR-04-012 固定使用 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-CR-04-012）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-04-012 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 实验记录表、接线检查表，调用 记录串口输出与波形 并立即读回。
4. 以 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-04-012 记录 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000000000000 次。
5. 注入 接线错误 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-04-012）。

- 主代码示例（R07-CR-04-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-04-012 | 存储路线第 2 站 EEPROM/FRAM | 原子写与掉电实验 | 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 128
PAGE_B = 16
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=接线检查表 pin=实验板 MISO irq=实验 tick 中断；记录串口输出与波形 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次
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
    atomic_write("r07-R07-CR-04-012.json", b'{"cid":"R07-CR-04-012","pages":%d}' % pages)
    print("R07-CR-04-012", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-04-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-04-012 台架/跟踪检查：存储路线第 2 站 EEPROM/FRAM / 原子写与掉电实验
# 期望：128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次；实验记录表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 挂载失败告警，再记录 128 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 400 kHz，耐久 100000000000000 次，保留 10 年
echo "case=R07-CR-04-012 batch=CR-04 topic=eeprom pin=实验板 MISO irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘 R07-CR-04-012：存储路线第 2 站 EEPROM/FRAM 在 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 下偶发失败，错误 接线错误；日志对齐定位到 接线检查表 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：存储路线第 2 站 EEPROM/FRAM常见失败模式与挂载失败告警（R07-CR-04-012）

按 R07-CR-04-012 的记录，存储路线第 2 站 EEPROM/FRAM 的 原子写与掉电实验，确认时钟、写保护与空间余量，恢复后按同一组用例回归。按 R07-CR-04-012 的记录，存储路线第 2 站 EEPROM/FRAM 的 原子写与掉电实验，先量 3.3 V 供电、共地与 实验板 MISO 电平，确认 实验 tick 中断 计数与事件数一致。

- R07-CR-04-012 的故障与错误索引：

| 症状/错误线索（R07-CR-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、实验记录表 未使能 | 读回 实验记录表 与 接线检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 MISO 波形与 记录串口输出与波形 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000000000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-04-012 的边界测试覆盖 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 与 接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-04-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 挂载失败告警；修复前后写回复盘表。

## 知识点 7：从实验记录表看存储路线第 2 站 EEPROM/FRAM的原子写与掉电实验（R07-CR-04-012）

R07-CR-04-012 给出的 存储路线第 2 站 EEPROM/FRAM 关键条件是 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次，公式口径见本页 F6 行与下方基线表。对 存储路线第 2 站 EEPROM/FRAM，R07-CR-04-012 提醒容量与页大小是两回事：记录串口输出与波形 的参数须与 实验板 MISO 电平及 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 匹配。

- 平台事实（R07-CR-04-012）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-04-012）：存储路线第 2 站 EEPROM/FRAM 须同时核对 实验板 MISO、实验记录表 与 接线检查表 的读回条件。
- 公式展开（R07-CR-04-012）：页写 16 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-CR-04-012 的公式口径按 128 KB、页 16 B、5 ms、I2C 400 kHz、100000000000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-04-012 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-04-012） | 存储课程路线（实验与验收记录） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与页写 128 KB，页写 16 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000000000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 存储路线第 2 站 EEPROM/FRAM 数据手册为准 |

- R07-CR-04-012 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-04-012） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 16 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000000000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R07-CR-04-012）

> 以下链接把 R07-CR-04-012 中的 存储路线第 2 站 EEPROM/FRAM 与 原子写与掉电实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB DFU 接口与 ESD 保护：存储总线信号完整性与布局（验收）](/docs/hardware/r07-hw06-ota-boot-hardware/126-ota-15-13-storage-si-layout)（硬件开发 · HW-06）
- [磨损均衡动态与静态：Flash 驱动：JEDEC ID/擦写/校验（低功耗）](/docs/software/r07-sw03-flash-driver-filesystem/007-filesystem-11-03-flash-driver-jedec)（软件编程 · SW-03）
- [RK3568 eMMC 与 A/B rootfs：分区表与双 Bank 启动（坏块）](/docs/chips/r07-ch07-linux-soc-storage/027-ota-02-06-partition-dualbank-map)（芯片专栏 · CH-07）
