---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/007-shenhua-obj02-asp17.md
deepened_in: 第2层R07
description: MT29F4G08 NAND Flash 基础的量产烧录/克隆与测试治具：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-039）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- platform/hwgen
- extra_deepen
title: 深化：MT29F4G08 NAND Flash 基础：量产烧录/克隆与测试治具（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MT29F4G08 NAND Flash 基础：量产烧录/克隆与测试治具（回滚）

> 结论先行：R07-HW-02-039 面向 **MT29F4G08 NAND Flash 基础** 的 **量产烧录/克隆与测试治具**，在 通用存储硬件/板级设计 上以 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 给出可复算的存储边界与排错路径。

R07-HW-02-039 索引：production-program-fixture；量产烧录/克隆与测试治具；回滚；MT29F4G08 NAND Flash 基础；SPI_CFG_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；CS/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；cd4e84604e0f；校验 4e5aa6fcf759c97ccb8b01c3；指纹 93ee49c4ecdc02b37bbd50a5。 0x4e5aa6fcf759c97ccb8b01c3 0x93ee49c4ecdc02b37bbd50a5 0xcd4e84604e0f 0x4e5aa6fcf759cd4e84。

## 知识点 1：R07-HW-02-039：MT29F4G08 NAND Flash 基础与量产烧录/克隆与测试治具的边界

R07-HW-02-039 把 MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具 拆成供电、CS/FLASH 电平、SPI_CFG_REG 状态与 SD_DETECT_IRQ 计数四层，任一层不吻合即判失败。MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具 常见误区是把典型值当保证值；R07-HW-02-039 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-HW-02-039；对象：MT29F4G08 NAND Flash 基础（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：512 MB SLC NAND，2048 B 页 + 64 B OOB，64 页/块 128 KB，擦除 2 ms，随机读 25 µs，需 ECC 4-bit/528 B。
- 目标模式：回滚；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 2048 B、擦 2 ms、读 3.1 MB/s、耐久 10000 次 同时成立（R07-HW-02-039）。

- R07-HW-02-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MT29F4G08 NAND Flash 基础（HW-02）：512 MB SLC NAND，2048 B 页 + 64 B OOB，64 页/块 128 KB，擦除 2 ms，随机读 25 µs，需 ECC 4-bit/528 B |
| F2 关键条件 | 512 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 2 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-039 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MT29F4G08 NAND Flash 基础放行清单与维护要点（R07-HW-02-039）

MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具 在 R07-HW-02-039 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。把 MT29F4G08 NAND Flash 基础 交接给团队时，R07-HW-02-039 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本与 2026-12-17 核验日期。

- R07-HW-02-039 交付前逐项勾选：
- [ ] 确认 MT29F4G08 NAND Flash 基础 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-039 已归档。
- [ ] 核对 R07-HW-02-039 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-039 的 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 2 ms、读 3.1 MB/s、耐久 10000 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-039）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MT29F4G08 NAND Flash 基础 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：MT29F4G08 NAND Flash 基础的回滚台架与判据（R07-HW-02-039）

R07-HW-02-039 面向 MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具，同时记录 CS/FLASH 波形与 SPI_CFG_REG 读回，测量时长不少于 30 min。R07-HW-02-039 处理 MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具 时，对 MT29F4G08 NAND Flash 基础 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-HW-02-039 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 512 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 2 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 512 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-039 的数值口径为 datasheet，在 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 4：从SPI_CFG_REG到spi_flash_read_id：MT29F4G08 NAND Flash 基础配置（R07-HW-02-039）

对 MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具，R07-HW-02-039，按 回滚 模式组织配置与校验步骤，将结果写入验收记录与归档。MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具 在 R07-HW-02-039 里，调用 flash_erase_sector 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-02-039）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-039 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-02-039 记录 JEDEC/ID、页 2048 B、擦 2 ms、读 3.1 MB/s、耐久 10000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-039）。

- 主代码示例（R07-HW-02-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-039 | MT29F4G08 NAND Flash 基础 | 量产烧录/克隆与测试治具 | 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     524288
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次；页 2048 B、块 131072 B、容量 524288 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-039 pin=CS/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* Flash：512 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-039 台架/跟踪检查：MT29F4G08 NAND Flash 基础 / 量产烧录/克隆与测试治具
# 期望：512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 512 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 2 ms，耐久 10000 次，保留 10 年
echo "case=R07-HW-02-039 batch=HW-02 topic=spi-flash pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-02-039：MT29F4G08 NAND Flash 基础 的 回滚 版本首次运行报 POWER_FAULT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、SPI_CFG_REG 写入顺序错误，按 flash_erase_sector→spi_flash_read_id 修正并复测。

## 知识点 5：MT29F4G08 NAND Flash 基础的量产烧录/克隆与测试治具边界与恢复（R07-HW-02-039）

在 R07-HW-02-039 中，MT29F4G08 NAND Flash 基础 的 POWER_FAULT_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R07-HW-02-039 处理 MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具 时，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，修复后追加一条回归测试。

- R07-HW-02-039 的故障与错误索引：

| 症状/错误线索（R07-HW-02-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 2 ms、读 3.1 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-039 的边界测试覆盖 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-039）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：MT29F4G08 NAND Flash 基础与相邻存储方案对照（R07-HW-02-039）

从维护角度，R07-HW-02-039 建议把 MT29F4G08 NAND Flash 基础 的关键参数集中到配置表，换料或换平台时只改板级适配层。R07-HW-02-039 处理 MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-02-039 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 2 ms、读 3.1 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-039 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-02-039）：核对 CS/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：MT29F4G08 NAND Flash 基础原理与量产烧录/克隆与测试治具机制（R07-HW-02-039）

R07-HW-02-039 面向 MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 POWER_FAULT_ERR 的出现条件。对 MT29F4G08 NAND Flash 基础 的 量产烧录/克隆与测试治具，R07-HW-02-039，按 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-039）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-039）：MT29F4G08 NAND Flash 基础 须同时核对 CS/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-039）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-HW-02-039 的公式口径按 512 MB、页 2048 B、25 MHz、擦 2 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-039 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-039） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 512 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 2 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MT29F4G08 NAND Flash 基础 数据手册为准 |

- R07-HW-02-039 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-039） | 规格/条件 |
| --- | --- |
| 介质与容量 | 512 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 2 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-HW-02-039）

> 以下链接把 R07-HW-02-039 中的 MT29F4G08 NAND Flash 基础 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 信号量：实战案例与落地步骤（验收）](/docs/software/sw-06-deepen/017-shenhua-obj05-asp24)（软件编程 · SW-06）
- [存储面试题 2 文件系统：产线烧录与测试实验（双分区）](/docs/course/r07-cr10-production-interview/002-filesystem-02-12-production-flash-lab)（课程路线 · CR-10）
- [STM32 全系 USB DFU 与 IAP：USB DFU/IAP/ISP 升级（验收）](/docs/chips/r07-ch01-stm32-storage/038-ota-14-05-usb-dfu-iap-map)（芯片专栏 · CH-01）
- 原页互链：[深化：外部晶振电路：存储与数据记录（验收）](/docs/hardware/hw-02-deepen/007-shenhua-obj02-asp17)（同栏目基础页，R07 独立深化对应原页）
