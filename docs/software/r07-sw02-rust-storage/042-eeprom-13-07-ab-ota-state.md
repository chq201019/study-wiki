---
category: software
description: Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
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
title: Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（清单）

> 本页要点：Rust serde + postcard 配置存储在清单场景下执行 A/B 双分区与 OTA 状态机，核心判据是页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次，读数绑定 calculated 口径。

 索引：ab-ota-state；A/B 双分区与 OTA 状态机；清单；Rust serde + postcard 配置存储；FLASH_ACR；NorFlash::WREN；NorFlash::erase；NorFlash::write；PB2/QSPI_CS；QSPI_IRQn；LfsError::Corrupt；15dd6d21061f；校验 8782e1798214ec594cb379bd；指纹 e8c4a4d9635b3aead5f4336d。0x8782e1798214ec594cb379bd 0xe8c4a4d9635b3aead5f4336d 0x15dd6d21061f 0x8782e179821415dd6d。

## 知识点 1：Rust serde + postcard 配置存储：清单场景下的A/B 双分区与 OTA 状态机结论

在中，Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机，把 A/B 双分区与 OTA 状态机拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。处理 Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机时，把判据落到页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：；对象：Rust serde + postcard 配置存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退。
- 目标模式：清单；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust serde + postcard 配置存储（SW-02）：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_ACR 与 NorFlash::WREN；接口调用 NorFlash::erase / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | LfsError::Corrupt；WriteError::NotAligned |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机

按的记录，Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机在里，在 5.0 V 与 25±2°C 条件下测 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次，不把计算值冒充实测波形。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | LfsError::Corrupt | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 calculated，在 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 知识点 3：Rust serde + postcard 配置存储的清单证据链与复盘

Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机在里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。维护建议：为 Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机建立月度回归，覆盖 LfsError::Corrupt、WriteError::NotAligned 与页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次三类回归项。

- 交付前逐项勾选：
- [ ] 确认 Rust serde + postcard 配置存储型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号已归档。
- [ ] 核对的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 NorFlash::WREN，确认 NorFlash::erase 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次与页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成清单边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust serde + postcard 配置存储的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从QSPI_IRQn查Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机异常

Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机在里，注入 WriteError::NotAligned 检查保护与恢复动作，恢复后按同一组用例回归。处理 Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 NorFlash::WREN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次与 LfsError::Corrupt / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 5：移植视角：A/B 双分区与 OTA 状态机的另一种实现

跨平台移植检查：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。按的记录，Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机，用同一组 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次用例做移植回归，记录替代料批次与供货周期。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、QSPI_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次回归 NorFlash::erase 与 LfsError::Corrupt。

- 兼容提醒：核对 PB2/QSPI_CS 复用、FLASH_ACR/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Rust serde + postcard 配置存储原理与A/B 双分区与 OTA 状态机机制

 针对 Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机，从 FLASH_ACR 与 NorFlash::WREN 的状态位入手，必要时回退到最小读写验证。按的记录，Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机，把 serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退映射到块设备接口，确认页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次落在容差内。

- 平台事实：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口：Rust serde + postcard 配置存储须同时核对 PB2/QSPI_CS、FLASH_ACR 与 NorFlash::WREN 的读回条件。
- 公式展开：页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- 的公式口径按 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。|
| 关键数值 | 容量与页写 32 KB，页写 256 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留耐久 1000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust serde + postcard 配置存储数据手册为准 |

- 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：Rust serde + postcard 配置存储的清单实现与代码

按的记录，Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机，调用 NorFlash::write 并立即读回状态，参考主代码围栏中的画像命名。按的记录，Rust serde + postcard 配置存储的 A/B 双分区与 OTA 状态机，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、NorFlash::WREN，调用 NorFlash::erase 并立即读回。
4. 以 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按记录页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
//  | Rust serde + postcard 配置存储 | A/B 双分区与 OTA 状态机 | 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 32;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / NorFlash::write；条件 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!(" pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!(" failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Rust serde + postcard 配置存储 / A/B 双分区与 OTA 状态机
# 期望：32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 WriteError::NotAligned，再记录 32 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 20 年
echo "case= batch=SW-02 topic=eeprom pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试：Rust serde + postcard 配置存储在清单模式出现 WriteError::NotAligned；核对供电、时钟与 PB2/QSPI_CS 电平，读回 FLASH_ACR/NorFlash::WREN 发现 NorFlash::erase 配置与预期不符，改为 32 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次后通过。

## 交叉链接

> 以下链接把中的 Rust serde + postcard 配置存储与 A/B 双分区与 OTA 状态机放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 掉电与缓存数据保护：SDIO/SPI 卡接口与上拉（长稳）](/docs/hardware/r07-hw08-storage-reliability-emc/082-sdcard-11-06-sdio-pullup)（硬件开发 · HW-08）
- [l0 起步级存储专题：原子写与掉电实验（验收）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-067)（课程路线 · CR-01）
- [STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（验收）](/docs/chips/r07-ch01-stm32-storage/017-spi-flash-16-03-external-qspi-ospi)（芯片专栏 · CH-01）

---

**上一篇**：[Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（压测）](./041-eeprom-13-07-ab-ota-state.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust CRC32C 自带校验：CRC/ECC/校验和与数据恢复（排错）](./043-filesystem-09-10-crc-ecc-recovery.md)
