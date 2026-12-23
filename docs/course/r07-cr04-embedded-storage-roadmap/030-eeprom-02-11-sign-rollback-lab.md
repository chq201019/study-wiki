---
category: course
description: 存储路线第 2 站 EEPROM/FRAM的签名与回滚实验：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/secure
- secure
- platform/course
- new
title: 存储路线第 2 站 EEPROM/FRAM：签名与回滚实验（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 2 站 EEPROM/FRAM：签名与回滚实验（低功耗）

> 核心结论：存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验必须同时核对实验板 CS 波形、验收评分表读回与故障复盘表状态，缺一不可。

 索引：sign-rollback-lab；签名与回滚实验；低功耗；存储路线第 2 站 EEPROM/FRAM；验收评分表；故障复盘表；完成掉电测试 100 次；填写验收复盘表；实验板 CS；掉电测试触发；挂载失败告警；0de56b713423；校验 da52225feb447f05a6e3de9f；指纹 5b7d876d3d29917b621a26d6。0xda52225feb447f05a6e3de9f 0x5b7d876d3d29917b621a26d6 0x0de56b713423 0xda52225feb440de56b。

## 知识点 1：边界先行：存储路线第 2 站 EEPROM/FRAM的签名与回滚实验

 处理存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验时，把存储路线第 2 站 EEPROM/FRAM 放进存储/文件系统/OTA 的可靠性预算，与挂载失败告警的恢复路径一并检查。就存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验而言，以 3.3 V 供电与故障复盘表状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：；对象：存储路线第 2 站 EEPROM/FRAM（CR-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验。
- 目标模式：低功耗；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、验收评分表读回与页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 2 站 EEPROM/FRAM（CR-04）：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验 |
| F2 关键条件 | 64 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 100 kHz，耐久 100000000000000 次，保留 15 年 |
| F3 寄存器/配置 | 验收评分表与故障复盘表；接口调用完成掉电测试 100 次 / 填写验收复盘表 |
| F4 引脚/通道 | 实验板 CS；中断/事件掉电测试触发 |
| F5 异常与边界 | 挂载失败告警；接线错误 |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储路线第 2 站 EEPROM/FRAM故障树与签名与回滚实验错误码

对存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验，按供电、引脚、寄存器、事件逐层排除，确认掉电测试触发计数与事件数一致。针对存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验，先查故障复盘表状态位与挂载失败告警的触发条件，记录恢复时间与损失数据范围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、验收评分表未使能 | 读回验收评分表与故障复盘表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查掉电测试触发事件计数、实验板 CS 波形与完成掉电测试 100 次返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次与挂载失败告警 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常挂载失败告警与接线错误；修复前后写回复盘表。

## 知识点 3：存储路线第 2 站 EEPROM/FRAM在寿命、速率与掉电间的权衡

在中，存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验，评估低功耗场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验在里，用同一组 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次用例做移植回归，记录替代料批次与供货周期。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、掉电测试触发与填写验收复盘表语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次回归完成掉电测试 100 次与挂载失败告警。

- 兼容提醒：核对实验板 CS 复用、验收评分表/故障复盘表位域与掉电测试触发语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：存储路线第 2 站 EEPROM/FRAM的签名与回滚实验

 处理存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验时，检查实验板 CS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。对存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验，按低功耗模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入验收评分表、故障复盘表，调用完成掉电测试 100 次并立即读回。
4. 以 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次条件触发读写/挂载/升级测试，保存实验板 CS 波形或日志与填写验收复盘表输出，按记录页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次。
5. 注入挂载失败告警对应异常，确认掉电测试触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 存储路线第 2 站 EEPROM/FRAM | 签名与回滚实验 | 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 64
PAGE_B = 16
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=故障复盘表 pin=实验板 CS irq=掉电测试触发；完成掉电测试 100 次 / 填写验收复盘表
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 接线错误；条件 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次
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
    print("", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：存储路线第 2 站 EEPROM/FRAM / 签名与回滚实验
# 期望：64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次；验收评分表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 故障复盘表 状态位、挂载失败告警 与 接线错误，再记录 64 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 100 kHz，耐久 100000000000000 次，保留 15 年
echo "case= batch=CR-04 topic=eeprom pin=实验板 CS irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例：低功耗验证中存储路线第 2 站 EEPROM/FRAM 触发“挂载失败告警”；现场先量 3.3 V 与实验板 CS，再用课程实验记录表 + 示波器/逻辑分析仪 + 开发板观察掉电测试触发与日志，读回验收评分表发现配置位未生效，修正后恢复 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次。

## 知识点 5：存储路线第 2 站 EEPROM/FRAM放行清单与维护要点

 处理存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。处理存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- 交付前逐项勾选：
- [ ] 确认存储路线第 2 站 EEPROM/FRAM 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与故障复盘表，确认完成掉电测试 100 次调用成功且无挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次与页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次。
- [ ] 完成低功耗边界测试：3.3 V 拉偏、满盘/断电与异常注入、接线错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向存储路线第 2 站 EEPROM/FRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的存储路线第 2 站 EEPROM/FRAM

对存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验，记录仪器带宽、采样率与触发电平，结果对着故障复盘表与掉电测试触发计数解释。对存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验，对存储路线第 2 站 EEPROM/FRAM 做空载与带载 A/B 对照，结果对着故障复盘表与掉电测试触发计数解释。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 64 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | 挂载失败告警 | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 calculated，在 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 CS 与故障复盘表。

## 知识点 7：存储路线第 2 站 EEPROM/FRAM的签名与回滚实验：手册口径

 面向存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验，从验收评分表与故障复盘表的状态位入手，这样能解释挂载失败告警的出现条件。在中，存储路线第 2 站 EEPROM/FRAM 的签名与回滚实验依赖完成掉电测试 100 次与填写验收复盘表的协作，任一返回错误都会让页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次偏离预期。

- 平台事实：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口：存储路线第 2 站 EEPROM/FRAM 须同时核对实验板 CS、验收评分表与故障复盘表的读回条件。
- 公式展开：页写 16 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- 的公式口径按 64 KB、页 16 B、5 ms、I2C 100 kHz、100000000000000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 容量与页写 64 KB，页写 16 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留耐久 100000000000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以存储路线第 2 站 EEPROM/FRAM 数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 64 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接

> 以下链接把中的存储路线第 2 站 EEPROM/FRAM 与签名与回滚实验放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB 读卡器桥接与 ESD：SDIO/SPI 卡接口与上拉（清单）](/docs/hardware/r07-hw04-sd-emmc-hardware/108-sdcard-09-06-sdio-pullup)（硬件开发 · HW-04）
- [04 描述符、元类与属性钩子](/docs/software/python/adv-04-descriptor)（软件编程 · SW-06）
- [ATmega2560 外部 SPI Flash 与 SD：外部 QSPI/OSPI 接口（加密）](/docs/chips/r07-ch05-avr-8051-msp430-storage/012-spi-flash-03-03-external-qspi-ospi)（芯片专栏 · CH-05）

---

**上一篇**：[存储路线项目 1 数据记录仪：接线与电平检查（高速）](./029-filesystem-09-04-wiring-level-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[存储路线第 3 站 SD/eMMC：文件系统挂载实验（高速）](./031-sdcard-03-07-fs-mount-lab.md)
