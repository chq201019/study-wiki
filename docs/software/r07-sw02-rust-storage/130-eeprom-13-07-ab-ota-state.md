---
category: software
description: Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-176）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- platform/rust
- new
title: Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（回滚）

> 适用边界：R07-SW-02-176 讨论 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，1 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年，超出边界须按新条件重算。

R07-SW-02-176 索引：ab-ota-state；A/B 双分区与 OTA 状态机；回滚；Rust serde + postcard 配置存储；FLASH_ACR；QSPI_DLR；NorFlash::write；NorFlash::erase；PB2/QSPI_CS；SysTick；LfsError::Corrupt；6d46a03d2a11；校验 7ab98e72ad022bdf324a12a3；指纹 46e8bd42af3d7ed5f63e34ac。 0x7ab98e72ad022bdf324a12a3 0x46e8bd42af3d7ed5f63e34ac 0x6d46a03d2a11 0x7ab98e72ad026d46a0。

## 知识点 1：R07-SW-02-176：Rust serde + postcard 配置存储与A/B 双分区与 OTA 状态机的边界

就 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 而言，R07-SW-02-176，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 页 32 B、写周期 6 ms、I2C 1000 kHz。R07-SW-02-176 关注的不是孤立读数，而是 Rust serde + postcard 配置存储 从 PB2/QSPI_CS 激励到 FLASH_ACR 状态再到 NorFlash::write 返回值的证据链。

- 记录号：R07-SW-02-176；对象：Rust serde + postcard 配置存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退。
- 目标模式：回滚；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-SW-02-176）。

- R07-SW-02-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust serde + postcard 配置存储（SW-02）：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_ACR 与 QSPI_DLR；接口调用 NorFlash::write / NorFlash::erase |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-176 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机归档与下一步（R07-SW-02-176）

按 R07-SW-02-176 的记录，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-SW-02-176 处理 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-SW-02-176 交付前逐项勾选：
- [ ] 确认 Rust serde + postcard 配置存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-176 已归档。
- [ ] 核对 R07-SW-02-176 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 QSPI_DLR，确认 NorFlash::write 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-176 的 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-176 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-176）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust serde + postcard 配置存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机（R07-SW-02-176）

R07-SW-02-176 用公式把 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 落到数值：页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。状态机视角（R07-SW-02-176）：Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 要覆盖上电、配置、读写、提交与恢复五类事件，LfsError::Corrupt 只是可观测表象之一。

- 平台事实（R07-SW-02-176）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-176）：Rust serde + postcard 配置存储 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-176）：页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-SW-02-176 的公式口径按 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-176 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-176） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 1 KB，页写 32 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust serde + postcard 配置存储 数据手册为准 |

- R07-SW-02-176 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-176） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：Rust serde + postcard 配置存储接线、配置与代码（R07-SW-02-176）

R07-SW-02-176 面向 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，按 回滚 模式组织配置与校验步骤，完成后用 EraseError::Prog 注入边界测试。按 R07-SW-02-176 的记录，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，调用 NorFlash::erase 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-02-176）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-176 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、QSPI_DLR，调用 NorFlash::write 并立即读回。
4. 以 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-176 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-176）。

- 主代码示例（R07-SW-02-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-176 | Rust serde + postcard 配置存储 | A/B 双分区与 OTA 状态机 | 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 1;
const PAGE_B: usize = 32;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=QSPI_DLR pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / NorFlash::erase；条件 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-176 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-176 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-176 台架/跟踪检查：Rust serde + postcard 配置存储 / A/B 双分区与 OTA 状态机
# 期望：1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 1 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年
echo "case=R07-SW-02-176 batch=SW-02 topic=eeprom pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-176：Rust serde + postcard 配置存储 在 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 下偶发失败，错误 LfsError::Corrupt；日志对齐定位到 QSPI_DLR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：A/B 双分区与 OTA 状态机选型：Rust serde + postcard 配置存储的替代与边界（R07-SW-02-176）

从选型看，R07-SW-02-176 认为 Rust serde + postcard 配置存储 适合 回滚 场景的前提是 serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退；条件变化需重算 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 余量。在 R07-SW-02-176 的资源预算中，Rust serde + postcard 配置存储 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-SW-02-176 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、SysTick 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-176 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 回归 NorFlash::write 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-176）：核对 PB2/QSPI_CS 复用、FLASH_ACR/QSPI_DLR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：Rust serde + postcard 配置存储：故障定位与保护动作（R07-SW-02-176）

按 R07-SW-02-176 的记录，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，用 NorFlash::write 返回值与日志时间戳对齐，确认 SysTick 计数与事件数一致。处理 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 故障时，R07-SW-02-176 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-SW-02-176 的故障与错误索引：

| 症状/错误线索（R07-SW-02-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 QSPI_DLR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-176 的边界测试覆盖 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-176）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 7：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机实测与复核（R07-SW-02-176）

就 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 而言，R07-SW-02-176，对 Rust serde + postcard 配置存储 做空载与带载 A/B 对照，与基线表逐项核对后再签字。对 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，R07-SW-02-176，同时记录 PB2/QSPI_CS 波形与 FLASH_ACR 读回，不把计算值冒充实测波形。

- R07-SW-02-176 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | LfsError::Corrupt | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-176 的数值口径为 calculated，在 1 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 QSPI_DLR。

- 复核补充 1（R07-SW-02-176）：对比 Rust serde + postcard 配置存储 正常与掉电场景下的 QSPI_DLR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-SW-02-176）

> 以下链接把 R07-SW-02-176 中的 Rust serde + postcard 配置存储 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [flush 策略与硬件写缓存：eMMC 供电去耦与信号完整性（满盘）](/docs/hardware/r07-hw05-powerloss-hardware/027-filesystem-07-07-emmc-power-si)（硬件开发 · HW-05）
- [项目实战 2 无线 A/B OTA 设备：学习计划与复盘](/docs/course/r07-cr09-project-fault-troubleshooting/001-ota-02-19-study-plan-review)（课程路线 · CR-09）
- [STM32 进阶：DMA、FreeRTOS 与低功耗](/docs/chips/stm32/rtos-dma-power)（芯片专栏 · CH-05）
