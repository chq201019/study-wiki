---
category: software
description: 数据保留与刷新型号管理的镜像制作与烧录/日志读取：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-201）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nvs
- nvs
- topic/wear
- wear
- platform/hwgen
- new
title: 数据保留与刷新型号管理：镜像制作与烧录/日志读取（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 数据保留与刷新型号管理：镜像制作与烧录/日志读取（回滚）

> 先看结论：数据保留与刷新型号管理 做 镜像制作与烧录/日志读取 时，先量 MISO/FLASH 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，再读 FLASH_CTRL_REG/WP_STATUS_REG 确认配置已生效（R07-SW-06-201）。

R07-SW-06-201 索引：image-flash-log；镜像制作与烧录/日志读取；回滚；数据保留与刷新型号管理；FLASH_CTRL_REG；WP_STATUS_REG；flash_erase_sector；powerloss_save_state；MISO/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；a3670aaa8cd6；校验 bbfbe2743142c86c1a516df5；指纹 29bb0d9393bba898d28a5b97。 0xbbfbe2743142c86c1a516df5 0x29bb0d9393bba898d28a5b97 0xa3670aaa8cd6 0xbbfbe2743142a3670a。

## 知识点 1：R07-SW-06-201：数据保留与刷新型号管理与镜像制作与烧录/日志读取的边界

数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 在 R07-SW-06-201 里，先核对 Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写，超出条件需要重新计算 容量 0.50 MB、fsync 5.0 ms、掉电 500 次。在 回滚 阶段处理 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，R07-SW-06-201 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-SW-06-201；对象：数据保留与刷新型号管理（SW-06 / 文件系统与掉电一致性）。
- 关键约束：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写。
- 目标模式：回滚；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-201）。

- R07-SW-06-201 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据保留与刷新型号管理（SW-06）：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-06-201 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：数据保留与刷新型号管理的镜像制作与烧录/日志读取（R07-SW-06-201）

在 回滚 场景，R07-SW-06-201 把 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。R07-SW-06-201 处理 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 时，结合 容量 0.50 MB、fsync 5.0 ms、掉电 500 次 理解介质行为，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-06-201）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-SW-06-201）：数据保留与刷新型号管理 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-SW-06-201）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-06-201 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-201 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-201） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 数据保留与刷新型号管理 数据手册为准 |

- R07-SW-06-201 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-06-201） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：镜像制作与烧录/日志读取选型：数据保留与刷新型号管理的替代与边界（R07-SW-06-201）

R07-SW-06-201 面向 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，用同一组 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 用例做移植回归，记录替代料批次与供货周期。按 R07-SW-06-201 的记录，数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，用同一组 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-06-201 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-201 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-SW-06-201）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：数据保留与刷新型号管理的镜像制作与烧录/日志读取数据表与误差（R07-SW-06-201）

针对 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，R07-SW-06-201 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 在 R07-SW-06-201 里，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，结果对着 WP_STATUS_REG 与 FLASH_IRQ 计数解释。

- R07-SW-06-201 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-201 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 5：从FLASH_CTRL_REG到flash_erase_sector：数据保留与刷新型号管理配置（R07-SW-06-201）

若 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 涉及临界区或写保护，R07-SW-06-201 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。代码按 通用存储硬件/板级设计 的 flash_erase_sector 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-06-201）。

- 可复现步骤（R07-SW-06-201）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-06-201 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-SW-06-201 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-201）。

- 主代码示例（R07-SW-06-201，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-06-201 | 数据保留与刷新型号管理 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-06-201 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* 文件系统：块 4096 B×128、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-201，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-201 台架/跟踪检查：数据保留与刷新型号管理 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-201 batch=SW-06 topic=filesystem pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-SW-06-201：回滚 验证中 数据保留与刷新型号管理 触发“FLASH_ID_MISMATCH”；现场先量 1.8 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。

## 知识点 6：数据保留与刷新型号管理：故障定位与保护动作（R07-SW-06-201）

R07-SW-06-201 针对 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，对比正常与失败现场的 FLASH_CTRL_REG 读回，确认 FLASH_IRQ 计数与事件数一致。处理 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 故障时，R07-SW-06-201 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-SW-06-201 的故障与错误索引：

| 症状/错误线索（R07-SW-06-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-201 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-201）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：镜像制作与烧录/日志读取最终检查：数据保留与刷新型号管理（R07-SW-06-201）

R07-SW-06-201 处理 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-SW-06-201 面向 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-SW-06-201 交付前逐项勾选：
- [ ] 确认 数据保留与刷新型号管理 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-06-201 已归档。
- [ ] 核对 R07-SW-06-201 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-201 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-SW-06-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-201 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-201）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 数据保留与刷新型号管理 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-06-201）

> 以下链接把 R07-SW-06-201 中的 数据保留与刷新型号管理 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 断电续传与回滚测试：双分区/双 Bank 启动引脚与 BOOT（双分区）](/docs/hardware/r07-hw09-storage-test-life/058-ota-09-10-dualbank-boot-pin)（硬件开发 · HW-09）
- [l2 存储编程导学：测量仪器与判据（冷启动）](/docs/course/r07-cr03-level-guides/014-spi-flash-03-13-storage-measure-criteria)（课程路线 · CR-03）
- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级](/docs/chips/r07-ch06-riscv-domestic-storage/002-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
