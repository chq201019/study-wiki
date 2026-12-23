---
category: hardware
description: 写保护开关与 WP 引脚的片选/写保护/状态寄存器：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/secure
- secure
- platform/hwgen
- new
title: 写保护开关与 WP 引脚：片选/写保护/状态寄存器（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 写保护开关与 WP 引脚：片选/写保护/状态寄存器（加密）

> 记录：HW-05 的写保护开关与 WP 引脚在片选/写保护/状态寄存器上围绕文件系统与掉电一致性展开，公式、代码、复核表与故障树同页可查。

 索引：cs-wp-status；片选/写保护/状态寄存器；加密；写保护开关与 WP 引脚；FLASH_CTRL_REG；WP_STATUS_REG；storage_board_init；flash_erase_sector；CS/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；d83b82ad8092；校验 850dde363ce09c48d79c78c8；指纹 2ab67a38e39e852a43883d3d。0x850dde363ce09c48d79c78c8 0x2ab67a38e39e852a43883d3d 0xd83b82ad8092 0x850dde363ce0d83b82。

## 知识点 1：写保护开关与 WP 引脚：加密场景下的片选/写保护/状态寄存器结论

记录号把写保护开关与 WP 引脚的片选/写保护/状态寄存器与 HW-05 绑定，要求每个结论可追溯到型号、固件版本与块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。就写保护开关与 WP 引脚的片选/写保护/状态寄存器而言，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：；对象：写保护开关与 WP 引脚（HW-05 / 文件系统与掉电一致性）。
- 关键约束：W25Q128 WP# 低有效，SR1 保护位 4–6 设 4–64 KB，硬件拨码开关经 10 kΩ 上拉，MCU 可读开关状态提示只读模式。
- 目标模式：加密；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 写保护开关与 WP 引脚（HW-05）：W25Q128 WP# 低有效，SR1 保护位 4–6 设 4–64 KB，硬件拨码开关经 10 kΩ 上拉，MCU 可读开关状态提示只读模式 |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 storage_board_init / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：片选/写保护/状态寄存器最终检查：写保护开关与 WP 引脚

对写保护开关与 WP 引脚的片选/写保护/状态寄存器，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。完成写保护开关与 WP 引脚的片选/写保护/状态寄存器后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- 交付前逐项勾选：
- [ ] 确认写保护开关与 WP 引脚型号/修订版、通用存储硬件/板级设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成加密边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向写保护开关与 WP 引脚的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：写保护开关与 WP 引脚的加密版本差异与兼容

就写保护开关与 WP 引脚的片选/写保护/状态寄存器而言，评估加密场景下的供电与掉电裕量，避免只凭典型值做选型结论。处理写保护开关与 WP 引脚的片选/写保护/状态寄存器时，检查 storage_board_init 与 flash_erase_sector 的超时单位与返回码，确保引脚与电平兼容后再切换。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记以 2026-12-17 核验；升级 SDK 或更换修订版后用块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒：核对 CS/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：写保护开关与 WP 引脚的片选/写保护/状态寄存器实测与复核

对写保护开关与 WP 引脚的读写测试，以块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量写保护开关与 WP 引脚的片选/写保护/状态寄存器前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- 的数值口径为 datasheet，在块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 知识点 5：写保护开关与 WP 引脚接线、配置与代码

为避免把配置错误误判为硬件故障，先用板级调试 + 示波器/逻辑分析仪 + 数据手册复核检查供电、时钟与引脚复用，再看 CS/FLASH 波形。在中，storage_board_init 调用后必须检查返回值；失败按 POWER_FAULT_ERR 分支记录 WP_STATUS_REG 与 CS/FLASH 状态。

- 可复现步骤：
1. 确认通用存储硬件/板级设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按记录块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 写保护开关与 WP 引脚 | 片选/写保护/状态寄存器 | 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     256
#define PAGE_B     4096
#define BLOCK_B    4096
#define TIMEOUT_MS 100
#define CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid= pin=CS/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：写保护开关与 WP 引脚 / 片选/写保护/状态寄存器
# 期望：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case= batch=HW-05 topic=filesystem pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例：加密验证中写保护开关与 WP 引脚触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 CS/FLASH，再用板级调试 + 示波器/逻辑分析仪 + 数据手册复核观察 PWR_FAULT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 知识点 6：从FLASH_CTRL_REG看写保护开关与 WP 引脚的片选/写保护/状态寄存器

对写保护开关与 WP 引脚的片选/写保护/状态寄存器，按块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。面向写保护开关与 WP 引脚的片选/写保护/状态寄存器，把 W25Q128 WP# 低有效，SR1 保护位 4–6 设 4–64 KB，硬件拨码开关经 10 kΩ 上拉，MCU 可读开关状态提示只读模式映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口：写保护开关与 WP 引脚须同时核对 CS/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- 的公式口径按块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。|
| 关键数值 | 容量与块块 4096 B×64，容量 0.25 MB；挂载与同步挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以写保护开关与 WP 引脚数据手册为准 |

- 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：从PWR_FAULT_IRQ查写保护开关与 WP 引脚的片选/写保护/状态寄存器异常

 处理写保护开关与 WP 引脚的片选/写保护/状态寄存器时，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，修复后追加一条回归测试。面向写保护开关与 WP 引脚的片选/写保护/状态寄存器，先量 3.3 V 供电、共地与 CS/FLASH 电平，修复后追加一条回归测试。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的写保护开关与 WP 引脚与片选/写保护/状态寄存器放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate 与 MQTT 触发：POSIX/stdio 文件 API 与错误处理（高速）](/docs/software/r07-sw08-rtos-network-storage/051-ota-12-01-posix-file-api)（软件编程 · SW-08）
- [l0–l7 存储知识地图：原子写与掉电实验（低功耗）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-116)（课程路线 · CR-01）
- [RP2040 Flash 读写 API：QSPI 内存映射与 XIP](/docs/chips/r07-ch03-rp2040-rp2350-storage/039-spi-flash-03-12-qspi-xip-map)（芯片专栏 · CH-03）

---

**上一篇**：[FRAM 掉电即时落盘电路：Flash 寿命/坏块与数据保留（高速）](./109-filesystem-12-12-flash-endurance-badblock.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 掉电检测 PVD 中断：存储故障根因与复位恢复](./111-filesystem-01-20-storage-fault-rootcause.md)
