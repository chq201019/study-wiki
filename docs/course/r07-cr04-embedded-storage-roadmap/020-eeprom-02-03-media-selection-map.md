---
category: course
description: 存储路线第 2 站 EEPROM/FRAM的介质分类与选型图：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 存储路线第 2 站 EEPROM/FRAM：介质分类与选型图（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 2 站 EEPROM/FRAM：介质分类与选型图（冷启动）

> 范围声明：只覆盖存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图，寄存器、引脚与存储参数按存储课程路线（实验与验收记录） 文档 2026-12-17 口径列出。

 索引：media-selection-map；介质分类与选型图；冷启动；存储路线第 2 站 EEPROM/FRAM；接线检查表；实验记录表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 CS；实验 tick 中断；挂载失败告警；e6c6d7ac7e82；校验 54e69c26db0c0441cb44db81；指纹 62e8cd76f6d6b7a479bdc867。0x54e69c26db0c0441cb44db81 0x62e8cd76f6d6b7a479bdc867 0xe6c6d7ac7e82 0x54e69c26db0ce6c6d7。

## 知识点 1：存储路线第 2 站 EEPROM/FRAM · 介质分类与选型图：冷启动结论与边界

按的记录，存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图，先固定实验板 CS 电平与接线检查表复位值，与挂载失败告警的恢复路径一并检查。处理存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图时，把判据落到页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次，每个结论都要能追溯到手册或读数。

- 记录号：；对象：存储路线第 2 站 EEPROM/FRAM（CR-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验。
- 目标模式：冷启动；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、接线检查表读回与页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 2 站 EEPROM/FRAM（CR-04）：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000000000 次，保留 20 年 |
| F3 寄存器/配置 | 接线检查表与实验记录表；接口调用创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 CS；中断/事件实验 tick 中断 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从接线检查表到创建第一个 Flash 读写实验：存储路线第 2 站 EEPROM/FRAM配置

接线前在中用万用表确认 3.3 V 极性与共地、实验板 CS 无短路，再上电执行创建第一个 Flash 读写实验初始化。执行存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图时，要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入接线检查表、实验记录表，调用创建第一个 Flash 读写实验并立即读回。
4. 以 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次条件触发读写/挂载/升级测试，保存实验板 CS 波形或日志与记录串口输出与波形输出，按记录页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次。
5. 注入挂载失败告警对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 存储路线第 2 站 EEPROM/FRAM | 介质分类与选型图 | 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 4
PAGE_B = 128
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=实验记录表 pin=实验板 CS irq=实验 tick 中断；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次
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
    atomic_write("r07-.json", b'{"cid":"","pages":%d}' % pages)
    print("", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：存储路线第 2 站 EEPROM/FRAM / 介质分类与选型图
# 期望：4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次；接线检查表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 实验记录表 状态位、挂载失败告警 与 验收未通过，再记录 4 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000000000 次，保留 20 年
echo "case= batch=CR-04 topic=eeprom pin=实验板 CS irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 排障：存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图出现挂载失败告警，复现条件 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次；保存实验记录表状态与实验板 CS 波形后排除外围，确认创建第一个 Flash 读写实验返回值被忽略，补错误检查后通过。

## 知识点 3：测量记录：介质分类与选型图在存储路线第 2 站 EEPROM/FRAM上的表现

在的冷启动实测卡里，存储路线第 2 站 EEPROM/FRAM 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。处理存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图时，同时记录实验板 CS 波形与接线检查表读回，测量时长不少于 30 min。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | 挂载失败告警 | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 calculated，在 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 CS 与实验记录表。

## 知识点 4：异常定位：存储路线第 2 站 EEPROM/FRAM的挂载失败告警

对存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图，断开外围只留最小系统复现，避免反复复位掩盖根因。在中，存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图，用创建第一个 Flash 读写实验返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、接线检查表未使能 | 读回接线检查表与实验记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查实验 tick 中断事件计数、实验板 CS 波形与创建第一个 Flash 读写实验返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次与挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常挂载失败告警与验收未通过；修复前后写回复盘表。

## 知识点 5：机制拆解：介质分类与选型图如何作用于存储路线第 2 站 EEPROM/FRAM

在中，存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图依赖创建第一个 Flash 读写实验与记录串口输出与波形的协作，任一返回错误都会让页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次偏离预期。就存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图而言，依据存储课程路线（实验与验收记录） 手册核对位域与复位值，这样能解释挂载失败告警的出现条件。

- 平台事实：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口：存储路线第 2 站 EEPROM/FRAM 须同时核对实验板 CS、接线检查表与实验记录表的读回条件。
- 公式展开：页写 128 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- 的公式口径按 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 容量与页写 4 KB，页写 128 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留耐久 100000000000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以存储路线第 2 站 EEPROM/FRAM 数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：介质分类与选型图选型：存储路线第 2 站 EEPROM/FRAM的替代与边界

 针对存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图，评估冷启动场景下的供电与掉电裕量，把差异写入迁移检查表。处理存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图时，把接线检查表、实验记录表位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、实验 tick 中断与记录串口输出与波形语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次回归创建第一个 Flash 读写实验与挂载失败告警。

- 兼容提醒：核对实验板 CS 复用、接线检查表/实验记录表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：存储路线第 2 站 EEPROM/FRAM的介质分类与选型图

在的最终归档中，存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对存储路线第 2 站 EEPROM/FRAM 的介质分类与选型图，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认存储路线第 2 站 EEPROM/FRAM 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与实验记录表，确认创建第一个 Flash 读写实验调用成功且无挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 4 KB、页 128 B、5 ms、I2C 1000 kHz、100000000000000 次与页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000000000 次。
- [ ] 完成冷启动边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向存储路线第 2 站 EEPROM/FRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的存储路线第 2 站 EEPROM/FRAM 与介质分类与选型图放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 OSPI Flash 与 PSRAM：量产烧录/克隆与测试治具（清单）](/docs/hardware/r07-hw02-flash-basics/161-spi-flash-09-18-production-program-fixture)（硬件开发 · HW-02）
- [mmap 文件映射与 msync：二进制格式与序列化落盘（高速）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-004)（软件编程 · SW-01）
- [RP2040 存储驱动与 CRC 校验：勘误与存储限制（加密）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-003)（芯片专栏 · CH-03）

---

**上一篇**：[存储路线项目 3 双向同步配置：坏块与磨损实验（冷启动）](./019-eeprom-11-09-badblock-wear-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[存储路线第 5 站掉电保护：产线烧录与测试实验（对照）](./021-filesystem-05-12-production-flash-lab.md)
